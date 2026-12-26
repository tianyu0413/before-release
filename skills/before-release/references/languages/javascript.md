# JavaScript and TypeScript releases

Adapted from [Trail of Bits](../../NOTICE.md).

## Compatibility and metadata

- Compare `engines.node`, advertised Node LTS support, package manager, lockfile and clean CI installs. Check workspace package boundaries and registry overrides. Look for credentials in project configuration without printing values.
- Verify package name, intended scope, repository, license, version, private flag and publishConfig in each package.json. Compare exports, entry points, module formats and declaration paths with the packed file list. Watch for missing generated files and source maps containing private source or paths.

## Quality and delivery

- Look for ESLint with Prettier, Biome or existing equivalents. Check independent type checking such as `tsc --noEmit` when bundling TypeScript. Verify documented imports against the installed package, including CommonJS and ESM where promised. Compare TypeDoc or equivalent API pages with shipped declarations.
- Inspect lifecycle hooks and existing pack reports without running them. Look for npm audit or equivalent advisory results. Account separately for compressed tarballs that require another inspection tool.
- Verify registry and ownership continuity, including an organization scope for team packages where appropriate. Review [npm trusted publishing](https://docs.npmjs.com/trusted-publishers/), release permissions, distribution tags and provenance for the actual version. Check that a prerelease does not move the stable tag.
