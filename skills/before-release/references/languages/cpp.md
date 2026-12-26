# C/C++ Release Practices

Adapted for read-only review from [Trail of Bits](../../NOTICE.md).

## Build system

Verify reproducible configuration without local toolchain paths. Keep an existing working build system.

## Language standard and portability

Check supported standards, compiler matrix and portability assumptions.

## Testing and quality engineering

Look for unit tests, sanitizer coverage and relevant parser tests. Never run project build scripts as part of review.

## Formatting and linting

Check formatting, compiler warnings and static analysis results.

## Documentation

Review public headers, examples, ABI compatibility statements and API documentation.

## Packaging and distribution

Check package metadata and notices, target platforms, debug paths, libraries and checksums in delivered archives.
