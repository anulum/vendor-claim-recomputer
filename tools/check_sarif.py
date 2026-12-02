# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# VENDOR-CLAIM-RECOMPUTER — actual scanner report acceptance
"""Refuse missing, malformed, finding-bearing or unsuccessful SARIF reports."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Decode one object while rejecting repeated keys at any nesting level.

    Parameters
    ----------
    pairs
        Ordered JSON object members supplied by the JSON decoder.

    Returns
    -------
    dict[str, object]
        The original members without ambiguous duplicate-key resolution.

    Raises
    ------
    ValueError
        If any member name occurs more than once.
    """
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON member")
        result[key] = value
    return result

MAX_REPORT_BYTES = 10 * 1024**2


def validate_report(path: Path) -> str:
    """Validate one complete actual scanner report under the zero-finding policy.

    Parameters
    ----------
    path
        Owned regular SARIF file produced by the preceding selected scanner step.

    Returns
    -------
    str
        Digest of exact accepted report bytes; not a producer authenticity proof.

    Raises
    ------
    OSError
        If the report cannot be read.
    ValueError
        If evidence is missing, malformed, oversized, unsuccessful or has findings.
    """
    if path.is_symlink() or not path.is_file():
        raise ValueError("scanner report must be an owned regular file")
    with path.open("rb") as stream:
        raw = stream.read(MAX_REPORT_BYTES + 1)
    if len(raw) > MAX_REPORT_BYTES:
        raise ValueError("scanner report exceeds its byte limit")
    value: object = json.loads(raw, object_pairs_hook=unique_object)
    if not isinstance(value, dict) or value.get("version") != "2.1.0":
        raise ValueError("supported SARIF version 2.1.0 is required")
    runs = value.get("runs")
    if not isinstance(runs, list) or not runs:
        raise ValueError("scanner report needs actual runs")
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("scanner run must be an object")
        tool = run.get("tool")
        driver = tool.get("driver") if isinstance(tool, dict) else None
        if (
            not isinstance(driver, dict)
            or not isinstance(driver.get("name"), str)
            or not driver["name"]
        ):
            raise ValueError("scanner run needs a named tool driver")
        if not isinstance(run.get("results"), list):
            raise ValueError("scanner run needs an explicit results population")
        if run["results"]:
            raise ValueError("scanner reported findings")
        invocations = run.get("invocations", [])
        if not isinstance(invocations, list):
            raise ValueError("scanner invocation population is malformed")
        for invocation in invocations:
            if (
                not isinstance(invocation, dict)
                or invocation.get("executionSuccessful") is not True
            ):
                raise ValueError("scanner invocation was not successful")
            for name in (
                "toolExecutionNotifications",
                "toolConfigurationNotifications",
            ):
                notifications = invocation.get(name, [])
                if not isinstance(notifications, list):
                    raise ValueError("scanner notifications are malformed")
                if any(
                    not isinstance(item, dict) or item.get("level", "warning") != "note"
                    for item in notifications
                ):
                    raise ValueError(
                        "scanner invocation has warning/error notifications"
                    )
    return hashlib.sha256(raw).hexdigest()


def main(arguments: Sequence[str] | None = None) -> int:
    """Check actual report files and retain absence/failure as a nonzero outcome.

    Parameters
    ----------
    arguments
        Trusted CLI tokens or actual process arguments when absent.

    Returns
    -------
    int
        Zero for all accepted reports, one for missing/refused reports.
        Invalid invocation uses status two. No scientific or producer claim.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    options = parser.parse_args(arguments)
    try:
        if options.directory.is_symlink() or not options.directory.is_dir():
            raise ValueError("scanner report directory must be owned")
        paths = sorted(options.directory.glob("*.sarif"))
        if not paths:
            raise ValueError("no scanner reports supplied")
        records = [
            {"path": str(path), "sha256": validate_report(path)} for path in paths
        ]
    except (OSError, UnicodeError, ValueError, RecursionError) as error:
        print(f"scanner reports refused: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"reports": records}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
