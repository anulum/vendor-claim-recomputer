# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# VENDOR-CLAIM-RECOMPUTER — repository construction preview
"""Read the scaffold file contract and report every missing member."""
import json
from pathlib import Path


def problems(root):
    spec = json.loads((root / "repository-layout.json").read_text(encoding="utf-8"))
    files = [p for p in spec["required_files"] if not (root / p).is_file()]
    # Git drops empty directories. Only directories containing versioned scaffold
    # content are enforced before a runtime surface first lands.
    dirs = [p for p in spec["required_directories"] if not (root / p).is_dir()]
    return sorted(files + dirs)


if __name__ == "__main__":
    missing = problems(Path(__file__).resolve().parents[1])
    if missing:
        raise SystemExit("Missing required paths: " + ", ".join(missing))
