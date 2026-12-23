#!/usr/bin/env python3
"""Build the CR-024 upstream-source assessment from immutable sibling snapshots.

This is an evidence extraction and integrity report, not an approval decision.
It records source-native lifecycle/approval fields without translating one
catalogue's vocabulary into another's. Vendor-reference counts are structural
only; this script does not validate vendor authority, currentness, or boundary
equivalence.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parent.parent
REGISTER = REPO / "assessments/cr-024/record-population-reconciliation.csv"
SNAPSHOT = REPO / "docs/is-semantic-architecture/target-id-snapshots.yaml"
RELATIONSHIPS = REPO / "relationships/v1-alpha/relationships.yaml"
EXPECTED_PINS = {
    "dea-catalog-information-system-services": "99ee85017e3b1ae9e77d2f471781791ff942b8c2",
    "dea-catalog-application-components": "1530a667a9eace490fa3344d9afa32fabfb93e64",
}


def load_yaml(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def distinct_systems(refs: Any) -> set[str]:
    if not isinstance(refs, list):
        return set()
    return {
        str(item.get("system")).strip()
        for item in refs
        if isinstance(item, dict) and item.get("system")
    }


def text_value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str(value)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iss-root", type=Path, required=True)
    parser.add_argument("--isc-root", type=Path, required=True)
    parser.add_argument("--output-csv", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    args = parser.parse_args()

    snapshot = load_yaml(SNAPSHOT)
    pins = snapshot.get("pinned_commits") or {}
    if pins != {**pins, **EXPECTED_PINS}:
        raise ValueError(f"Snapshot pins do not match the CR-024 baseline: {pins}")

    relationship_doc = yaml.safe_load(RELATIONSHIPS.read_text(encoding="utf-8")) or []
    if isinstance(relationship_doc, dict):
        relationship_doc = relationship_doc.get("relationships") or []
    relationship_index = {
        item.get("id"): item for item in relationship_doc
        if isinstance(item, dict) and item.get("id")
    }

    roots = {
        "dea-catalog-information-system-services": args.iss_root,
        "dea-catalog-application-components": args.isc_root,
    }
    source_names = {
        "dea-catalog-information-system-services": "ISS",
        "dea-catalog-application-components": "ISC",
    }
    findings: list[str] = []
    observations: list[str] = []
    rows: list[dict[str, str]] = []
    counters: dict[str, int] = {
        "interfaces_assessed": 0,
        "service_sources": 0,
        "component_sources": 0,
        "source_files_found": 0,
        "source_files_missing": 0,
        "service_exposure_declarations_confirmed": 0,
        "service_exposure_declarations_missing": 0,
        "legacy_anchor_registry_only": 0,
        "source_native_approval_defined": 0,
        "source_native_approval_not_defined": 0,
    }

    with REGISTER.open(encoding="utf-8", newline="") as stream:
        input_rows = list(csv.DictReader(stream))

    for item in input_rows:
        counters["interfaces_assessed"] += 1
        repo_key = (
            "dea-catalog-information-system-services"
            if item["binding_type"] == "service"
            else "dea-catalog-application-components"
        )
        root = roots[repo_key]
        source_path = root / item["binding_source_path"]
        if not source_path.is_file():
            counters["source_files_missing"] += 1
            findings.append(f"{item['interface_id']}: missing {source_names[repo_key]} source {item['binding_source_path']}")
            source = {}
        else:
            counters["source_files_found"] += 1
            source = load_yaml(source_path)

        if repo_key.endswith("information-system-services"):
            counters["service_sources"] += 1
            lifecycle = text_value(source.get("lifecycle_status"))
            governance = source.get("governance") or {}
            approval = text_value(governance.get("approval_status")) or "not_defined_in_source_record"
            contract_status = text_value((source.get("service_contract") or {}).get("contract_status"))
            owner = text_value(governance.get("functional_owner"))
            steward = text_value(governance.get("steward"))
            evidence_text = text_value(governance.get("source_and_evidence"))
            exposed = source.get("exposed_via") or []
            declaration_match = item["interface_id"] in exposed
            if declaration_match:
                counters["service_exposure_declarations_confirmed"] += 1
            else:
                relation = relationship_index.get(item["exposure_relationship_id"]) or {}
                registry_match = (
                    relation.get("source_id") == item["binding_target_id"]
                    and relation.get("target_id") == item["interface_id"]
                    and relation.get("relationship_type") == "dea:exposes"
                )
                if item.get("legacy_anchor") == "yes" and registry_match:
                    counters["legacy_anchor_registry_only"] += 1
                    declaration_match = "legacy_anchor_registry_only"
                    observations.append(
                        f"{item['interface_id']}: legacy anchor is asserted by the pinned "
                        "dea:exposes relationship registry but is absent from the source "
                        "service exposed_via list"
                    )
                else:
                    counters["service_exposure_declarations_missing"] += 1
                    findings.append(
                        f"{item['interface_id']}: source service does not declare this id "
                        "in exposed_via and no matching legacy-anchor registry exception applies"
                    )
        else:
            counters["component_sources"] += 1
            lifecycle = text_value(source.get("lifecycle_status") or source.get("status"))
            governance = source.get("governance") or {}
            approval = text_value(governance.get("approval_status")) or "not_defined_in_source_record"
            contract_status = ""
            owner = text_value(governance.get("functional_owner") or source.get("owner"))
            steward = text_value(governance.get("steward"))
            evidence_text = text_value(governance.get("source_and_evidence"))
            declaration_match = "not_applicable_component_binding"

        if approval == "not_defined_in_source_record":
            counters["source_native_approval_not_defined"] += 1
        else:
            counters["source_native_approval_defined"] += 1

        refs = source.get("external_references") or []
        systems = sorted(distinct_systems(refs))
        rows.append({
            "assessment_baseline_sha": item["assessment_baseline_sha"],
            "interface_id": item["interface_id"],
            "interface_record_path": item["record_path"],
            "binding_type": item["binding_type"],
            "source_catalogue": source_names[repo_key],
            "source_id": item["binding_target_id"],
            "source_record_path": item["binding_source_path"],
            "source_revision": item["binding_source_revision"],
            "source_record_found": str(source_path.is_file()).lower(),
            "source_name": text_value(source.get("name")),
            "source_lifecycle_status": lifecycle or "not_defined_in_source_record",
            "source_approval_status": approval,
            "source_contract_status": contract_status or "not_applicable",
            "source_functional_owner": owner,
            "source_steward": steward,
            "source_vendor_reference_count": str(len(refs) if isinstance(refs, list) else 0),
            "source_distinct_vendor_system_count": str(len(systems)),
            "source_vendor_systems": "; ".join(systems),
            "source_evidence_text_present": str(bool(evidence_text)).lower(),
            "service_exposure_declaration_check": str(declaration_match),
            "interface_vendor_evidence_review": "pending_independent_review",
            "source_governance_review": "extracted_not_approved",
            "assessment_note": (
                "Source-native fields extracted from immutable pinned snapshot; "
                "structural vendor-reference counts are not substantive verification."
            ),
        })

    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.output_csv.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]) if rows else [])
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "schema": "dea.if.cr024-upstream-source-assessment.v1",
        "source_pins": EXPECTED_PINS,
        "counts": counters,
        "findings": findings,
        "observations": observations,
        "decision_effect": "none; no interface or upstream source approval/lifecycle state is modified",
        "limitations": [
            "This report extracts source-native metadata and validates service exposed_via declarations.",
            "An absent source approval field is not interpreted as approval or rejection.",
            "Vendor references are counted but not independently verified for authority, currentness, or boundary equivalence.",
            "Owner and steward strings are recorded as declared; authority and operational accountability require separate corroboration.",
        ],
    }
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 1 if findings or counters["source_files_missing"] else 0


if __name__ == "__main__":
    sys.exit(main())
