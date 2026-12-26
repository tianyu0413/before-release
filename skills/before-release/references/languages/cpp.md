# C and C++ releases

Adapted from [Trail of Bits](../../NOTICE.md).

## Portability

- Compare the declared language standard with the minimum compiler and SDK versions. Check extensions on Clang, GCC and MSVC where supported. Inspect CI evidence from multiple toolchains when portability is advertised.
- For CMake inspect presets, out-of-tree configuration, install targets, exported include paths and downstream package discovery. Keep working Make or other builds. Check a clean consumer build for absolute source paths, local libraries and undeclared flags.

## Quality and documentation

- Look for unit tests such as GoogleTest integrated with CTest. Inspect AddressSanitizer and UndefinedBehaviorSanitizer results, separate ThreadSanitizer jobs for concurrency, and Valgrind leak checks where applicable. For parsers review existing fuzz test coverage and regression fixtures.
- Check warning baselines such as `-Wall -Wextra`, project-specific warning exceptions, clang-format and clang-tidy in CI. Confirm public headers build in isolation. Compare Doxygen output and examples with installed headers.

## Distribution

- For libraries compare ABI compatibility claims, symbol visibility, install layout and exported targets against a downstream sample. Check vcpkg or Conan recipes against release versions and source checksums where used.
- For tools match each archive to OS, CPU and runtime dependencies. Inspect debug paths, linked libraries, licenses and checksums. For container images check the final runtime contents and account separately for earlier layers.
