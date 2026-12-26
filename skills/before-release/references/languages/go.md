# Go Release Practices

Adapted for read-only review from [Trail of Bits](../../NOTICE.md).

## Module setup

Verify the module path, major version suffix, minimum Go version and go.sum. Check replace directives for local paths.

## Project layout

Inspect command entry points and internal packages. Confirm intended public imports.

## Testing, formatting, and linting

Review test, formatting, vet, race and dependency results on supported platforms.

## Documentation

Check exported API comments and usage examples against the released module.

## Publishing and releases

Compare module versions and tags, including monorepo subdirectories. Review binary build paths, trimpath use, checksums and provenance.
