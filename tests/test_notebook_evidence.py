# SPDX-License-Identifier: GPL-3.0-only
"""Run after the CMake build: python -m unittest discover -s tests"""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1]/"scripts/notebook_evidence.py"


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.module = runpy.run_path(str(SCRIPT))
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_command_files_and_determinism(self):
        out = self.root/"a"
        with contextlib.redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(self.module["main"]([str(out)]), 0)
        evidence = json.loads((out/"evidence.json").read_text())
        self.assertEqual(json.loads(stdout.getvalue()), evidence)
        for name, digest in evidence["files_sha256"].items():
            self.assertEqual(hashlib.sha256((out/name).read_bytes()).hexdigest(), digest)
        self.assertEqual(self.module["write"](self.root/"b"), evidence)
        self.assertTrue(self.module["write"](self.root/"c", seed=7)["passed"])
        with self.assertRaises(FileExistsError):
            self.module["write"](out)

    def test_unavailable_backend_is_an_error(self):
        for backend in ("cuda", "rocm"):
            with self.assertRaisesRegex(RuntimeError, "not available"):
                self.module["write"](self.root/backend, backend=backend)
            self.assertFalse((self.root/backend).exists())

    def test_uncompensated_sum_is_reported(self):
        # Replace the native result by a plain sum of the same values.
        scope = self.module["write"].__globals__
        real = scope["_call"]

        def plain(program, *arguments):
            done = real(program, *arguments)
            if "--input" in arguments and done.returncode == 0:
                raw = Path(arguments[arguments.index("--input")+1]).read_bytes()
                total = scope["_plain"](scope["struct"].unpack("=%dd" % (len(raw)//8), raw))
                output = json.loads(done.stdout)
                output["result_hex"] = scope["struct"].pack(">d", total).hex()
                done.stdout = json.dumps(output)
            return done

        scope["_call"] = plain
        evidence = self.module["write"](self.root/"plain")
        self.assertFalse(evidence["passed"])
        self.assertFalse(evidence["checks"]["shuffled_cancellation_error_over_bound"]["passed"])


if __name__ == "__main__":
    unittest.main()
