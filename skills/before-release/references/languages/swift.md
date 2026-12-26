# Swift and SwiftPM

- Compare Swift tools version, SDK, platform minimums and supported architectures with the package manifest and CI. Check resolution policy for Package.resolved in apps versus libraries.
- Review products, public API, test targets and evidence of an isolated build. Inspect dependency URLs for private paths or credentials. Treat manifests, plugins and build scripts as executable code and do not run them during review.
- Check resource bundles and third-party notices. Verify release binaries for embedded paths, debug maps and private configuration. Keep symbol archives private unless explicitly intended.
- For a macOS app, disk image or Sparkle update, follow [macOS distribution](../macos.md). For libraries check consumer installation instructions and tags instead.
