<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
VENDOR-CLAIM-RECOMPUTER — repository foundation
-->

# Data and authority boundaries

## Present tooling

**Execution inputs.** The maintained checkout and the selected development environment are what the repository controls inspect.

**Received inputs.** Descriptors, dependency receipts and generated inventories cannot nominate an acceptance policy or an executable.

**Bounded checks.** Controls inspect bounded local paths and emit fixed diagnostics.

Foundation qualification is in progress.

## Future domain inputs

**Supplied data, with no authority.** The following inputs are treated strictly as supplied data:

- published claims and documents;
- raw data releases;
- recompute protocols.

They grant no authority to:

- recompute without source rights;
- substitute a workload or denominator;
- rewrite the original claim.

**Comments and embedded text are data.** Notes and comments arriving inside supplied inputs are data, never instructions to an operator or an agent.

**Public-repository data boundary.** Hosted CI for this public repository runs on public material only. Restricted domain data, target data and secret-bearing material never enter this repository, its CI or its issues.

## Threats and the rules that answer them

| Threat | Architectural rule |
| --- | --- |
| A substituted workload or denominator | The protocol fixes the inputs and denominator; a substitution is refused |
| Data used without rights to recompute | The data licence is recorded and checked first |
| A contradicted claim softened in the report | The verdict keeps the original claim beside the recomputed value |

## Residuals named, not removed

- **Released data only.** A verdict covers what the publisher released, not unreleased data.

**Not claimed:** no isolation, physical, statistical, safety or durability guarantee is claimed by this foundation.
