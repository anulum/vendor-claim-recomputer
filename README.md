<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

<p align="center">
  <img src="docs/assets/vendor_claim_recomputer_header.png" width="1280" alt="Vendor Claim Recomputer — a source claim and its independent recomputation meet at a common metric and denominator">
</p>

# Vendor Claim Recomputer

[![Repository correctness](https://github.com/anulum/vendor-claim-recomputer/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/anulum/vendor-claim-recomputer/actions/workflows/ci.yml)
[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/anulum)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-anulum-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/anulum)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24981684.svg)](https://doi.org/10.5281/zenodo.24981684)

Vendor Claim Recomputer is being built as an independent evidence tool: it re-derives a published hardware performance claim from the raw data its publisher released, under a pinned, versioned recompute protocol, and seals a verdict per claim: agrees, disagrees, or cannot be recomputed, with the reason. It covers:

- the claim exactly as published, with its source and conditions;
- the raw data release with its locator, digest and licence;
- versioned recompute protocols, one per metric family;
- the sealed verdict, with the original claim kept intact.

Vendor Claim Recomputer is part of the **SCPN Quantum Computing Systems** group (SCPN-QUANTUM-COMPUTING-SYSTEMS). The [group and project map](https://github.com/anulum/scpn-quantum-control/blob/main/docs/ecosystem.md) shows the group's repositories, their dependencies and where this repository sits.

**What this checkout holds:** repository validation tooling and documentation only. Full foundation qualification is in progress.

There is no recompute or verdict command, no registered record format, and no recomputed claim or verdict.

**What does not exist yet:**

- a recompute protocol or its CI;
- a claim or data-release record;
- a verdict;
- a registered record schema.

## Boundary

**What this project owns:**

| Record | Scope |
|---|---|
| Claim | The claim exactly as published: metric, value, uncertainty, device, date and conditions |
| Recompute protocol | One metric family's required inputs, formula and source, agreement rule and tolerance |
| Data release | The publisher's raw data with its locator, digest and licence |
| Verdict | Agrees, disagrees or cannot be recomputed, with the reason |

**Static imports:** none from the group's other repositories; it reads their public records by digest. A dependency between the group's repositories is a pinned local release (a wheel and its digest), never a sibling path or an editable install, and it points one way only.

**Records read without importing their code:**

| Source | Records consumed |
|---|---|
| Publishers' documents and data releases | the claim, its document and its raw data, by locator and digest |

**Downstream:** library and command-line users, and the Studio typed-document viewer, read its verdicts by digest.

**Explicit non-claims and operating boundaries:**

- Absent source rights, a substituted workload or a substituted denominator lead to refusal.
- Confirmed, contradicted and insufficient-evidence cases are all shown, with the original claim intact.
- It is independent of what it checks: it never imports another repository's internals and reads only public records and releases, by digest.

## Current tooling

Repository controls inspect:

- metadata and source attribution;
- workflows and dependency alignment;
- native documentation and repository inventory;
- preflight orchestration.

Metadata declares architecture-only maturity with empty implemented domain capability and claim inventories.

- Use the exact environment in [Contributing](CONTRIBUTING.md).
- Full CI and preflight belong in CI or in an explicitly admitted pre-push environment.
- See [Validation](VALIDATION.md) for the maintained validation scope.

## Intended evidence

Every verdict will recompute the published metric from the released raw data under a pinned protocol version, with the original claim, its denominator and the data licence recorded beside it.

None of the planned record schemas is registered or qualified by this foundation.

## Documentation and support

Read [Architecture](ARCHITECTURE.md), [support](SUPPORT.md), [security reporting](SECURITY.md) and [citation metadata](CITATION.cff).

Every release's source archive is deposited on Zenodo under the concept DOI [10.5281/zenodo.24981684](https://doi.org/10.5281/zenodo.24981684), which resolves to the newest version.

**Not claimed:**

- a hosted service or a released package;
- a public CI status;
- a recomputed claim, a protocol or a verdict.

## Licence

Source is licensed under [AGPL-3.0-or-later](LICENSE). A commercial licence is available through the contact in [NOTICE](NOTICE.md).

<p align="center">
  <a href="https://www.anulum.li">
    <img src="docs/assets/protoscience_logo.png" height="44" alt="PROTOSCIENCE">
  </a>
  <br><br>
  <a href="https://www.anulum.li">
    <img src="docs/assets/brand/anulum_aaa_transparent.png" height="70" alt="ANULUM">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.anulum.li">
    <img src="docs/assets/fortis_studio_logo.jpg" height="70" alt="Fortis Studio">
  </a>
  <br>
  <em>Developed by <a href="https://www.anulum.li">ANULUM</a> / Fortis Studio under PROTOSCIENCE</em>
</p>

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-12-02. Requests for permission: contact the
rightsholder through the contact listed in this repository.
