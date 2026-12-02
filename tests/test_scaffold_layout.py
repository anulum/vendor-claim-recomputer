# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# VENDOR-CLAIM-RECOMPUTER — repository construction preview
"""Exercise the scaffold check through its public command in a real copy."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ScaffoldTest(unittest.TestCase):
    def test_present_and_removed_required_file(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "candidate"
            shutil.copytree(root, target, ignore=shutil.ignore_patterns(
                ".git", ".venv", ".artifacts", "__pycache__"))
            command = [sys.executable, str(target / "tools/preflight.py")]
            subprocess.run(command, check=True)
            (target / "NOTICE.md").unlink()
            refused = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(refused.returncode, 0)
            self.assertIn("NOTICE.md", refused.stderr)
