cmake_minimum_required(VERSION 3.20)
project(gw_cpp VERSION 0.1.0 LANGUAGES CXX)

add_library(gw_cpp src/numeric.cpp)
target_include_directories(gw_cpp PUBLIC include)
target_compile_features(gw_cpp PUBLIC cxx_std_20)
target_compile_options(gw_cpp PRIVATE -Wall -Wextra -Wpedantic)

enable_testing()
add_executable(test_numeric tests/test_numeric.cpp)
target_link_libraries(test_numeric PRIVATE gw_cpp)
add_test(NAME numeric COMMAND test_numeric)
