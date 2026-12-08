<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

# Architecture

## Current executable surface

The checkout contains:

- repository validation tooling;
- dedicated tests;
- workflow definitions;
- native documentation.

No domain component of Vendor Claim Recomputer is implemented yet. The metadata keeps domain capabilities, claims and qualified record formats empty.

## Intended data flow

1. **Record.** The claim is recorded exactly as published, with its document digest.
2. **Fetch.** The raw data release is recorded with its locator, digest and licence.
3. **Recompute.** The metric is re-derived under the pinned protocol for its family.
4. **Verdict.** A sealed verdict states agreement, disagreement or why the claim cannot be recomputed.

## Ownership

**This project owns** the planned Vendor Claim Recomputer records and their boundary rules.

**Owned elsewhere:**

| Responsibility | Owner |
|---|---|
| execution on quantum hardware | SCPN QC HAL |
| error-correction analysis | SCPN QC QEC |
| benchmarks | SCPN QC Bench |

## Interpretation

- **Same metric, same denominator.** A recomputation that changes either is refused.
- **Original intact.** The claim is never rewritten.

Read [the documentation architecture](docs/ARCHITECTURE.md) for the planned records, domain rules and schema identifiers.
