# Rust Release Practices

Adapted for read-only review from [Trail of Bits](../../NOTICE.md).

## Toolchain and edition

Verify the edition, minimum supported Rust version and CI lanes. Check the lockfile policy for the distribution type.

## Crate-level lints

Review formatting, Clippy, feature coverage, docs and unsafe-code policy without imposing unrelated lint changes.

## Supply-chain checks

Review dependency advisory and license checks. Inspect build scripts and proc macros as data.

## Publishing to crates.io

Check Cargo metadata, package include rules, examples, tag and registry identity. Look for trusted publishing and dry-run evidence.

## Binary distribution

Inspect binary target triples, debug paths, private resources, checksums and attestations for each archive.
