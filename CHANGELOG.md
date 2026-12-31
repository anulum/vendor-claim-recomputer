<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

# Changelog

## [Unreleased]

### Added

- The README carries the Zenodo DOI badge of the release archive's concept record and one sentence on the archive; CITATION.cff and codemeta.json state the concept DOI, and the documentation check accepts that one DOI and refuses every other.

### Changed

- `NOTICE.md` and `README.md` date the text and data mining reservation 6 December 2026, the day it was first
  stated in this repository.
- The development locks take `pymdown-extensions` 14.1 (GHSA-f37v-jhx3-fwrv, GHSA-rqp6-q632-qw36,
  GHSA-prvm-5m5m-wh9v, GHSA-w87c-rh4m-rw6g), `coverage` 7.18.1, `tomlrt` 2.4.1, `types-Markdown` 3.11.5.20261229,
  `types-PyYAML` 6.0.12.20261230, `types-jsonschema` 4.26.0.20261230, `python-debian` 1.2.0, `zizmor` 1.34.0 and
  `webcolors` 26.12.1.
- Each dependency edge in `dependency-provenance.json` names the version that the lock selects; a test compares them.
- The offline link check opens `index.html` for an address that ends in a folder.
- The accessibility tests run the check on a site one page above its limit.
- A child process that gets no input reads an empty one instead of the input of the caller.
- `repository-domain.json` and its schema no longer hold the field `validation_profile`.
- Time limits of the tests and of the repository checks are at least 300 and 600 seconds.
- The development tools, the workflow actions and the native tools move to their newest compatible releases, among them
  uv 0.14.0, ruff 0.17.8, mypy 2.5.0, Vale 3.33.1, OSV-Scanner 2.8.1 and CodeQL 2.27.7. The development environment
  uses CPython 3.13.18; the supported range is unchanged. The shared foundation tools are release 0.3.1. Vale 3.33.1
  also reports matches that releases since 3.30.0 could miss.
- The CodeQL workflow compares the bundle it downloads with the byte count in the receipt. A test binds the download to
  the version, the digest and the byte count of the receipt.
- The licence texts of lychee and OSV-Scanner, which their releases leave out, lie in `tools/native-licences` and are no
  longer downloaded. Digest and size are checked as before.
- Every pinned download is repeated up to eight times over about four minutes after a server fault or a broken connection.
  Digest and size are checked as before.
- Dependabot opens no version pull requests here. Its alerts stay enabled.
- The source-provenance check accepts headers and sidecar records that end in any year from 2026 to the current UTC
  year, the same year in both copyright lines. Before, it accepted only 2026.
- The receipt-pinning tools (workflow rules, dependency alignment, native tool bootstrap) are now one shared
  release, identical in every foundation; this repository's own data moved to `tools/foundation.toml`. Two new
  preflight checks prove that the shared files are exactly their release (`shared-tools`) and that every pinned
  receipt digest and size holds (`foundation-pins`); pins are brought to their fixed point by the repository's own
  `tools/foundation_pins.py`.
- Combining the CI test shards now requires complete evidence for every case. Each shard records the options
  that could narrow its run, every collected case and its exit status. The combine and record jobs refuse a shard
  that did not finish cleanly or ran with a deselection, keyword, marker, last-failed, failed-first or
  maximum-failure option, and any collected case without exactly one passed setup, call and teardown in that
  order, as well as a phase of a case that was not collected. The checks report must state pass, check_passed and
  exit code zero for every check, and only the tests may be deferred to the shards. Previously a missing case, a
  missing teardown, swapped phases or a check that contradicted itself could still combine to 100 % coverage.
- Development tools move to ruff 0.17.7, playwright 1.66.0, types-Markdown 3.11.4.20261206, types-PyYAML
  6.0.12.20261206 and uv 0.13.14, in the direct pins, the hash lock and the dependency receipt. CI selects uv
  0.13.14 by its release digest, the development container starts from the image of that release, and CodeQL
  runs `github/codeql-action` v4.39.6 by commit. The workflow receipt records each selection.
- The Markdown lint compares repeated headings only among siblings, so each release in the changelog carries its own Added, Changed and Fixed headings.

<!-- towncrier release notes start -->

## [0.1.0] - 2026-12-08

### Added

- Repository practices: CodeMeta, Security Insights and MAINTAINERS records; harden-runner as the first step of every CI job; a dependency review on pull requests; Semgrep, OSV-Scanner, typos, Vale, yamllint, pymarkdown and toml-sort checks; an offline link check, a WCAG 2.2 AA accessibility check and an llms.txt index of the built site; a development container; Conventional commit subjects; and changelog fragments.
- Repository foundation at architecture-only maturity: identity and legal texts, governance, architecture and threat model, native documentation, the seven repository validation controls, the single process launcher and seven bounded workflows. It replaces the construction preview of 2026-12-02.
- Four planned record schemas, declared by name only; none is registered or qualified.
- CI runs the tests in four duration-balanced shards beside the repository checks. A plan job assigns every test module to exactly one shard, longest first, from the durations recorded on main; a combine job states full acceptance only after it verifies that each shard ran exactly its planned modules, each test once, with no failure or skip, and that the shards' raw coverage combines to 100 %.
- Each test shard's observations open with the interpreter profile: the optimisation level, pytest's assertion mode, the Python and pytest versions and the loaded plugins. The combine job refuses a missing, malformed, optimised, non-rewriting or disagreeing profile.
- The Scorecard workflow publishes its result to the OpenSSF Scorecard service from one job, the single exception to the read-only workflow rule: it holds an identity token besides read access to the contents.

### Changed

- The brand marks take version 2 of the shared brand kit: the ANULUM company logo, the Fortis Studio logo and the PNG marks in `docs/assets/brand/` carry the shared house metadata set and name no editing tool; their decoded pixels are unchanged. The ANULUM logo, the Fortis Studio logo and the ANULUM company logo are now licensed under LicenseRef-Owner-Supplied-Emblem, like the other brand marks.
