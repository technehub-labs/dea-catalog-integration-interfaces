#!/usr/bin/env python3
"""Build a bounded catalogue exposure report for one canonical exposer.

This reference consumer delegates record selection to the governed query CLI.
It does not infer runtime dependencies or mutate catalogue content.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def build_report(root: Path, exposer_id: str) -> dict[str, Any]:
    query_script = root / "scripts" / "query_catalogue.py"
    completed = subprocess.run(
        [sys.executable, str(query_script), "--root", str(root),
         "--exposer-id", exposer_id],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or "catalogue query failed")

    query_result = json.loads(completed.stdout)
    if query_result.get("schema") != "dea.if.query-result.v1":
        raise ValueError("unsupported query response schema")

    interfaces = []
    for item in query_result.get("results", []):
        assertions = [
            edge for edge in item.get("exposure_assertions", [])
            if edge.get("relationship_type") == "dea:exposes"
            and edge.get("source_id") == exposer_id
        ]
        if not assertions:
            continue
        interfaces.append({
            "interface_id": item["id"],
            "name": item.get("name", ""),
            "record_path": item.get("record_path", ""),
            "classification": item.get("classification", {}),
            "lifecycle_status": item.get("lifecycle_status", ""),
            "approval_status": item.get("approval_status", ""),
            "binding": item.get("binding", {}),
            "exposure_assertions": assertions,
        })

    return {
        "schema": "dea.if.consumer-impact.v1",
        "consumer_profile": "dea.if.consumer.architecture-impact.v1",
        "scope": "catalogue_exposure_assertions_only",
        "exposer_id": exposer_id,
        "authority": query_result.get("authority", {}),
        "counts": {
            "interfaces": len(interfaces),
            "exposure_assertions": sum(
                len(item["exposure_assertions"]) for item in interfaces
            ),
        },
        "interpretation_limits": [
            "This report describes asserted catalogue exposure, not runtime dependency.",
            "It does not establish consumer identity, endpoint deployment or reachability.",
            "Lifecycle status and governance approval status are separate fields.",
        ],
        "interfaces": interfaces,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path,
        default=Path(__file__).resolve().parents[2],
        help="catalogue checkout root (default: repository root)",
    )
    parser.add_argument(
        "--exposer-id", required=True,
        help="canonical service or component ID used as dea:exposes source",
    )
    parser.add_argument("--output", type=Path, help="write JSON to this path")
    args = parser.parse_args()

    try:
        report = build_report(args.root.resolve(), args.exposer_id)
        payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload, encoding="utf-8", newline="")
        else:
            sys.stdout.write(payload)
    except (OSError, RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
