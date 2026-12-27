# Python releases

Adapted from [Trail of Bits](../../NOTICE.md). Distinguish a standalone script, application and published library.

## Compatibility and quality

- Compare `requires-python` in pyproject.toml, documented versions, tested interpreters and wheel tags where applicable. Check the minimum, a current interpreter and relevant intermediate versions. Look for explicit evidence on promised older runtimes and check native dependencies per platform.
- Compare the declared runtime dependencies with imports in installed code. Confirm the documented workflow works outside the developer's virtual environment and checkout. Check that development extras do not mask missing runtime dependencies.
- Retain a working toolchain. For missing coverage consider uv for environments and builds, Ruff for lint and format checks, mypy or ty for types and pytest for tests. Check versions or lockfiles for reproducibility. Look for dependency advisory reports such as pip-audit.
- For parsers inspect malformed input, boundary tests and property tests such as Hypothesis. For a public API check docstring coverage, built examples and generated pdoc, Sphinx or MkDocs pages linked from the README.

## Distribution

- For a library inspect build backend, package discovery, metadata, license files, entry points and package data. Compare wheel and source distribution inventories. Check installation from both archives in clean environments and verify imports resolve outside the source tree. For a standalone script check the documented interpreter and isolated invocation instead.
- For native extensions match ABI, OS and architecture tags to test evidence. Check built wheels for embedded local paths and private configuration. Record archive formats the scanner cannot unpack for separate inspection.

## PyPI

Trace the distribution files and their digests from the reviewed revision to upload. For automated releases check that a protected upload job consumes the same build, including the [trusted publishing](https://docs.pypi.org/trusted-publishers/) identity where used. Check the project, repository, workflow, environment and index, especially test versus production. Inspect available [publish attestations](https://peps.python.org/pep-0740/) separately from build provenance. Never test by uploading.
