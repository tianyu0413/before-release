# Rust releases

Adapted from [Trail of Bits](../../NOTICE.md).

## Compatibility and quality

- Compare the edition and `package.rust-version` in Cargo.toml with test results for the minimum and stable compilers. Check workspace members, target-specific dependencies and lockfile policy. Verify default, minimal and supported optional feature combinations.
- Review cargo test including doctests, cargo fmt, Clippy and cargo doc results. For public libraries consider `missing_docs` and `rustdoc::broken_intra_doc_links`. Where callers require recoverable errors inspect the project's policy on `clippy::unwrap_used`, `clippy::expect_used` and `clippy::panic`.
- Check whether `forbid(unsafe_code)` fits the crate. Where unsafe code is required, look for documented safety invariants and targeted tests. Audit dependencies separately. Compare cargo audit advisory results with cargo deny license and source policy. Treat build scripts and procedural macros as untrusted input.

## Packages and binaries

- Verify SPDX expression, description, repository, docs.rs output and examples. Inspect the actual package inventory for missing workspace files, unintended resources and path-only dependencies. Look for a clean package dry run.
- For crates.io check registry ownership and [trusted publishing](https://crates.io/docs/trusted-publishing). If cargo-release manages versions and tags, ensure only one job owns publishing.
- For binaries inspect dist or GoReleaser outputs per target triple. Check bundled libraries, debug paths, private resources, checksums and attestations.
