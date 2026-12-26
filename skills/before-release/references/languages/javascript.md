# JavaScript/TypeScript Release Practices

Adapted for read-only review from [Trail of Bits](../../NOTICE.md).

## Supported versions

Compare engines, supported Node versions, package manager and CI matrix.

## Package metadata

Review package name, intended scope, SPDX identifier, lockfile policy, exports, file allowlist and private flags. Inspect the packed file list for secrets and source maps.

## Formatting, linting, and type checking

Look for lint and type checking results independent of the bundler. Inspect lifecycle hooks without running them.

## Documentation

Verify examples and the public TypeScript surface, including declarations in the shipped package.

## Publishing to npm

Check registry, provenance, trusted publishing, dependency audit results and release permissions. Never run publishing commands during review.
