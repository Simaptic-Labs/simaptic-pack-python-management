# Changelog

All notable changes to `simaptic-pack-python-management` are documented here, in the
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format. Versions follow
[semver](https://semver.org): patch for a module fix, minor for a new module or
option, major for a removed or renamed module or a removed option.

## [1.0.1]

### Fixed

- All custom-generate modules had `from empire` imports, causing `ModuleNotFoundError` at startup. Renamed to `from simaptic`.

## [1.0.0]

### Added

- Initial release: the `python-management` modules, split from Empire core.
