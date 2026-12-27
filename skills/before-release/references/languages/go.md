# Go releases

Adapted from [Trail of Bits](../../NOTICE.md).

## Module and API

- Check the canonical module path in go.mod against documented imports, major-version suffixes and submodule directories. Compare the Go directive and toolchain with actual builds. Review go.sum, vendoring policy, local replace directives and workspace assumptions that disappear for consumers.
- Compare command entry points under `cmd/` and private packages under `internal/` with the [module layout](https://go.dev/doc/modules/layout). Identify any accidentally public packages. Review exported identifier comments, error contracts and runnable examples as consumers see them on pkg.go.dev.

## Quality

Look for clean module tests across packages, race detector results on supported targets, gofmt, go vet and configured golangci-lint checks where used. Distinguish module advisories from reachable findings in govulncheck reports. Verify CGO and cross-compilation assumptions against actual builds.

## Release

- [Module publishing](https://go.dev/doc/modules/publishing) can happen through a public tag alone. Check subdirectory tag prefixes and module versions before publication. Treat fetched versions as immutable. Recommend a new patch for corrections.
- For binaries inspect local builds, GoReleaser or other CI outputs, target pairs, build paths, trimpath use, embedded version information, checksums and provenance. Verify module and binary releases correspond to the intended source revision.
