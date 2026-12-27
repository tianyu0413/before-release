# Ruby releases

Adapted from [Trail of Bits](../../NOTICE.md).

## Runtime and dependencies

- Match `required_ruby_version` in the gemspec to documented support and test results. Check the minimum and current supported interpreters. For native extensions inspect platform variants and build prerequisites.
- Compare gemspec runtime dependencies with the Bundler development environment. Inspect lockfile policy and keep local Bundler configuration and vendor/bundle out of published files. Look for an installation test outside the source checkout.
- Review RSpec or Minitest results and any RuboCop configuration. Check intentional exceptions and examples against the installed gem.

## RubyGems

- Match gem name, version, license and metadata such as `source_code_uri` and `changelog_uri` to the release. Inspect the built gem inventory for missing library files, executables, notices or private credentials.
- Check the intended registry, approved owners and continuity of access for team packages. Review [trusted publishing](https://guides.rubygems.org/trusted-publishing/) and the protected workflow identity. Do not change ownership or push a gem during review.
