## [0.6.3] - 2026-12-18

### Fixed

- The Nigeria demo lists the household's cells to calculate without dpath, so it works with policyengine-core releases that no longer load `dpath.util`, and it accepts person and group names that contain a slash or are empty.


## [0.6.2] - 2026-11-16

### Changed

- Require Python 3.11 or later.


## [0.6.1] - 2026-10-12

### Changed

- Migrated push workflow from the expired `POLICYENGINE_GITHUB` PAT to a short-lived GitHub App token (`APP_ID` / `APP_PRIVATE_KEY`), so the `versioning` job can push the "Update PolicyEngine Nigeria" commit that triggers Test, Publish, and Deploy. Matches the pattern already used by policyengine-core, policyengine-us, microdf, and policyengine-canada.
- Publish to PyPI with trusted publishing (OIDC) from the `pypi` environment instead of a stored API token.


## [0.5.4] - 2026-03-07

### Changed

- Use org-level reusable GitHub Actions workflows for lint and changelog checks.


## [0.5.3] - 2026-03-06

### Changed

- Switch from black to ruff format.


## [0.5.2] - 2026-02-24

### Changed

- Migrated from changelog_entry.yaml to towncrier fragments to eliminate merge conflicts.


# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.6.0] - 2026-02-24 17:31:10

### Added

- Python 3.14 support. Dropped Python 3.10 and below.

## [0.5.1] - 2023-04-19 14:12:33

### Fixed

- API deployment action.

## [0.5.0] - 2023-04-19 13:01:35

### Added

- Parameter metadata for all parameters.

### Fixed

- MTR calculation bugs.

## [0.4.2] - 2023-03-25 14:38:37

### Fixed

- Data syntax updated for new Core version.

## [0.4.1] - 2023-02-12 03:34:30

### Added

- Tax integration test.

## [0.4.0] - 2023-02-11 14:44:00

### Added

- Formula for marginal_tax_rate.

## [0.3.0] - 2023-02-11 13:43:36

### Added

- Personal income tax logic.

## [0.2.0] - 2023-02-11 13:23:04

### Added

- Live site requirements.

## [0.1.0] - 2023-02-11 12:49:53

### Added

- Consolidated relief allowance.

## [0.0.2] - 2023-02-10 01:54:05

### Fixed

- Entity bugs.

## [0.0.1] - 2023-02-09 00:00:00

### Added

- Initial Nigeria template.



[0.6.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.5.1...0.6.0
[0.5.1]: https://github.com/PolicyEngine/policyengine-ng/compare/0.5.0...0.5.1
[0.5.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.4.2...0.5.0
[0.4.2]: https://github.com/PolicyEngine/policyengine-ng/compare/0.4.1...0.4.2
[0.4.1]: https://github.com/PolicyEngine/policyengine-ng/compare/0.4.0...0.4.1
[0.4.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.3.0...0.4.0
[0.3.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.2.0...0.3.0
[0.2.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.1.0...0.2.0
[0.1.0]: https://github.com/PolicyEngine/policyengine-ng/compare/0.0.2...0.1.0
[0.0.2]: https://github.com/PolicyEngine/policyengine-ng/compare/0.0.1...0.0.2

