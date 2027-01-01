# SPDX-License-Identifier: GPL-3.0-only
"""Accuracy and timing evidence for the native compensated sum.

    python scripts/notebook_evidence.py OUTPUT_DIRECTORY [--seed SEED]
        [--backend cpu] [--program build/gw_cpp_benchmark]

Build the C++ program first. Inputs are generated here, written as binary64
files and summed by the program. The reference is exact integer arithmetic.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import platform
import random
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "gw-cpp/sum-evidence/1"
BACKENDS = ("cpu", "cuda", "rocm")
UNIT = Fraction(1, 2**53)
REJECTED = {"nan": [1., float("nan")], "infinity": [1., float("inf")], "overflow": [1.7e308, 1.7e308]}


def inputs(seed):
    """Deterministic input arrays, from easy to strongly cancelling."""
    rng = random.Random(seed)
    uniform = [rng.random() for _ in range(65536)]
    wide = [(rng.random()-.5)*2.**rng.randint(-60, 60) for _ in range(16384)]
    pairs = [x for v in wide for x in (v, -v)]
    rng.shuffle(pairs)
    cancelling = pairs+[rng.random() for _ in range(64)]
    rng.shuffle(cancelling)
    return {"empty": [], "large_cancellation": [1e16, 1., -1e16],
            "harmonic": [1./k for k in range(1, 65537)], "uniform": uniform,
            "wide_range": wide, "shuffled_cancellation": cancelling}


def _exact(values):
    # Every finite binary64 value is an integer multiple of 2^-1074.
    total = 0
    for value in values:
        numerator, denominator = value.as_integer_ratio()
        total += numerator*(2**1074//denominator)
    return Fraction(total, 2**1074)


def _bound(values, exact):
    """Error bound of a compensated sum: 2u|S| + 2 n^2 u^2 sum|x|."""
    return 2*UNIT*abs(exact)+2*len(values)**2*UNIT**2*_exact([abs(v) for v in values])


def _ratio(result, exact, bound):
    error = abs(Fraction(result)-exact)
    return 0. if error == 0 else float("inf") if bound == 0 else float(error/bound)


def _plain(values):
    total = 0.
    for value in values:
        total += value
    return total


def _call(program, *arguments):
    return subprocess.run([str(program), *map(str, arguments)], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True)


def write(directory, seed=20270101, backend="cpu", program=ROOT/"build/gw_cpp_benchmark", repeat=25):
    """Write into a new directory; an existing one is never modified."""
    if backend not in BACKENDS:
        raise ValueError("unknown backend")
    listing = _call(program, "--backends")
    if listing.returncode:
        raise RuntimeError("benchmark program failed: "+listing.stderr.strip())
    available = json.loads(listing.stdout)
    if not available[backend]:
        raise RuntimeError("backend not available in this build: "+backend)
    directory = Path(directory)
    directory.mkdir(parents=True)
    (directory/"inputs").mkdir()
    digests, results, timing, checks, compiler = {}, {}, {}, {}, None

    def save(name, values):
        content = struct.pack("=%dd" % len(values), *values)
        (directory/"inputs"/(name+".f64")).write_bytes(content)
        digests["inputs/%s.f64" % name] = hashlib.sha256(content).hexdigest()
        return directory/"inputs"/(name+".f64")

    plain_failures = 0
    for name, values in inputs(seed).items():
        done = _call(program, "--backend", backend, "--input", save(name, values), "--repeat", repeat)
        if done.returncode:
            raise RuntimeError("%s: %s" % (name, done.stderr.strip()))
        output = json.loads(done.stdout)
        value = struct.unpack(">d", bytes.fromhex(output["result_hex"]))[0]
        exact = _exact(values)
        bound = _bound(values, exact)
        plain = _plain(values)
        plain_failures += _ratio(plain, exact, bound) > 1
        results[name] = {"count": len(values), "result": value, "result_hex": output["result_hex"],
                         "exact_rounded": float(exact), "absolute_error": float(abs(Fraction(value)-exact)),
                         "error_bound": float(bound), "plain_sum": plain,
                         "plain_sum_absolute_error": float(abs(Fraction(plain)-exact))}
        checks[name+"_error_over_bound"] = (_ratio(value, exact, bound), 1.)
        timing[name] = {k: output[k] for k in ("count", "repeat", "minimum_seconds", "median_seconds")}
        compiler = output["compiler"]
    # The inputs must be hard enough that an uncompensated sum fails.
    checks["inputs_passed_by_plain_sum"] = (len(results)-plain_failures, 3)
    checks["invalid_inputs_accepted"] = (sum(
        _call(program, "--backend", backend, "--input", save("rejected_"+name, values)).returncode != 4
        for name, values in REJECTED.items()), 0)
    checks["unavailable_backends_accepted"] = (sum(
        _call(program, "--backend", name, "--input", directory/"inputs/uniform.f64").returncode != 3
        for name in BACKENDS if not available[name]), 0)

    for name, table in (("results.json", results), ("timing.json", timing)):
        content = (json.dumps(table, indent=2, sort_keys=True, allow_nan=False)+"\n").encode("ascii")
        (directory/name).write_bytes(content)
        if name != "timing.json":
            digests[name] = hashlib.sha256(content).hexdigest()
    configuration = {"seed": seed, "backend": backend, "repeat": repeat}
    evidence = {
        "schema": SCHEMA, "qualification": "numerical fixture", "configuration": configuration,
        "configuration_sha256": hashlib.sha256(
            json.dumps(configuration, sort_keys=True).encode()).hexdigest(),
        "environment": {"machine": platform.machine(), "byte_order": sys.byteorder,
                        "python": platform.python_version(), "compiler": compiler,
                        "available_backends": available},
        "checks": {name: {"value": value, "limit": limit, "passed": bool(value <= limit)}
                   for name, (value, limit) in checks.items()},
        "files_sha256": digests,
    }
    evidence["passed"] = all(c["passed"] for c in evidence["checks"].values())
    (directory/"evidence.json").write_text(
        json.dumps(evidence, indent=2, sort_keys=True)+"\n", encoding="ascii")
    return evidence


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=Path)
    parser.add_argument("--seed", type=int, default=20270101)
    parser.add_argument("--backend", choices=BACKENDS, default="cpu")
    parser.add_argument("--program", type=Path, default=ROOT/"build/gw_cpp_benchmark")
    args = parser.parse_args(argv)
    evidence = write(args.directory, args.seed, args.backend, args.program)
    print(json.dumps(evidence, indent=2, sort_keys=True))
    return 0 if evidence["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
