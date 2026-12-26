# Python Release Practices

Adapted for read-only review from [Trail of Bits](../../NOTICE.md).

## Supported Python versions

Match the declared Python floor to tests on the minimum and a current interpreter. Separate runtime dependencies from development tools.

## Documentation

Check installation and examples from an exported checkout. For libraries, verify public API documentation links and build results.

## Packaging

Check project metadata, included data files, license and entry points in the actual wheel and source distribution. Inspect native wheels per platform. A standalone script need not have package metadata.

## Publishing to PyPI

Review the intended index and trusted publishing settings, distribution hashes and provenance. Never use a live upload to test readiness.

## Quality extras worth adding before release

Look for tests of malformed inputs, type checks and lint evidence. Retain working tooling. For local tools verify isolated operation without the developer's virtual environment.
