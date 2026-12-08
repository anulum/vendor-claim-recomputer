<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

# Decision: keep independent recomputation of published claims in Vendor Claim Recomputer

## Context

Published hardware metrics are compared without a way to check them. A tool that recomputes each claim from its released raw data under a pinned protocol turns a stated number into a checked one, or states exactly why it cannot.

## Decision

**What Vendor Claim Recomputer owns:**

- claim;
- recompute protocol;
- data release;
- verdict.

**What it imports:** none from the group's other repositories; it reads their public records by digest.

**Owned elsewhere:**

| Responsibility | Owner |
|---|---|
| execution on quantum hardware | SCPN QC HAL |
| error-correction analysis | SCPN QC QEC |
| benchmarks | SCPN QC Bench |

## Consequences

**What can be qualified now:** repository governance and validation tooling, before domain code exists.

**What it cannot qualify:** unimplemented schemas, checks or records.

**Architectural consequences:**

- Every verdict names its protocol version.
- The original claim is stored unchanged beside the verdict.
- A dependency between the group's repositories is a pinned local release (a wheel and its digest), never a sibling path or an editable install, and it points one way only.
