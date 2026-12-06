<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

# Repository architecture

## Current executable tooling

**What it contains:** the repository's metadata, source-provenance, workflow, dependency-alignment, documentation, inventory and preflight controls.

**What each control does:** it inspects its fixed, declared local scope.

**What received metadata cannot do:** select another acceptance policy or grant domain authority.

Foundation qualification is in progress.

## Intended domain boundaries

| Record | Responsibility | Required evidence |
| --- | --- | --- |
| Claim | The claim exactly as published: metric, value, uncertainty, device, date and conditions | Publication locator and digest |
| Recompute protocol | One metric family's required inputs, formula and source, agreement rule and tolerance | Formula source and version |
| Data release | The publisher's raw data with its locator, digest and licence | Licence that permits recomputation |
| Verdict | Agrees, disagrees or cannot be recomputed, with the reason | Protocol version and the original claim intact |

## Isolation

- **Licence first.** Data without rights to recompute is refused.
- **Dependencies.** A dependency between the group's repositories is a pinned local release (a wheel and its digest), never a sibling path or an editable install, and it points one way only.

## Planned record schemas

- `vendor_claim_recomputer.claim.v1`
- `vendor_claim_recomputer.recompute_protocol.v1`
- `vendor_claim_recomputer.data_release.v1`
- `vendor_claim_recomputer.verdict.v1`

These are planned identifiers. None of them is registered or qualified here.

Read [validation tooling](validation-tooling.md) for the executable repository interfaces.
