# Swift and SwiftPM

- Compare Swift tools version, SDK, platform minimums and supported architectures with the package manifest and local or CI results. Check resolution policy for Package.resolved in apps versus libraries.
- Review products, public API, test targets and evidence of an isolated build. Inspect dependency URLs for private paths or credentials. Treat manifests, plugins and build scripts as executable code and do not run them during review.
- Check resource bundles and third-party notices. Verify release binaries for embedded paths, debug maps and private configuration. Keep symbol archives private unless explicitly intended.
- For distributed macOS apps, disk images or Sparkle updates, follow [macOS distribution](../macos.md). For libraries check consumer installation instructions and any release tags.
