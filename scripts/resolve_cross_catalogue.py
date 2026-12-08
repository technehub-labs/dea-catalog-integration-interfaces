#!/usr/bin/env python3
"""Resolve explicit cross-catalogue Integration Interface traceability.

The IFI catalogue and its dea:exposes registry remain authoritative for
interfaces and exposers. API specifications are read only from explicit
specifies assertions in API records. System-function execution context is
reported separately and is never promoted to an interface relationship.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

RECORD_GLOB = "entities/v1-alpha/interfaces/**/interface.yaml"
REGISTRY_PATH = Path("relationships/v1-alpha/relationships.yaml")
SNAPSHOT_PATH = Path("docs/is-semantic-architecture/target-id-snapshots.yaml")
API_GLOB = "entities/v1-alpha/**/*.yaml"
FUNCTION_GLOB = "entities/v1-alpha/**/function.yaml"


def load_mapping(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def load_records(root: Path, pattern: str, expected_type: str | None = None):
    for path in sorted(root.glob(pattern)):
        record = load_mapping(path)
        if expected_type is None or record.get("type") == expected_type:
            yield path, record


def git_revision(root: Path) -> str:
    """Return the exact checked-out source revision when root is a Git clone."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unavailable"


def relationship_is_verified_active(edge: dict[str, Any]) -> bool:
    provenance = edge.get("provenance") or {}
    return (
        edge.get("status") == "active"
        and provenance.get("verification_status") == "verified"
    )


def build_report(
    root: Path,
    api_root: Path | None = None,
    isf_root: Path | None = None,
    interface_id: str | None = None,
) -> dict[str, Any]:
    root = root.resolve()
    records = list(load_records(root, RECORD_GLOB))
    by_id = {str(record.get("id", "")): (path, record) for path, record in records}
    registry = load_mapping(root / REGISTRY_PATH)
    snapshot = load_mapping(root / SNAPSHOT_PATH)
    snapshots = snapshot.get("snapshots") or {}
    pins = snapshot.get("pinned_commits") or {}

    exposures_by_interface: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for edge in registry.get("relationships") or []:
        if edge.get("relationship_type") == "dea:exposes":
            exposures_by_interface[str(edge.get("target_id", ""))].append(edge)

    api_by_interface: dict[str, list[dict[str, Any]]] = defaultdict(list)
    orphan_api_targets: list[dict[str, str]] = []
    api_source_mismatches: list[dict[str, str]] = []
    api_record_count = 0
    if api_root:
        for path, api in load_records(api_root.resolve(), API_GLOB, "API"):
            api_record_count += 1
            api_id = str(api.get("id", ""))
            for edge in api.get("relationships") or []:
                if edge.get("relationship_type") != "specifies":
                    continue
                target_id = str(edge.get("target_id", ""))
                if str(edge.get("source_id", "")) != api_id:
                    api_source_mismatches.append({
                        "api_id": api_id,
                        "relationship_id": str(edge.get("id", "")),
                        "source_id": str(edge.get("source_id", "")),
                    })
                    continue
                if target_id not in by_id:
                    orphan_api_targets.append({
                        "api_id": api_id,
                        "relationship_id": str(edge.get("id", "")),
                        "target_id": target_id,
                        "record_path": path.relative_to(api_root.resolve()).as_posix(),
                    })
                api_by_interface[target_id].append({
                    "api_id": api_id,
                    "api_name": str(api.get("name", "")),
                    "api_record_path": path.relative_to(api_root.resolve()).as_posix(),
                    "relationship_id": str(edge.get("id", "")),
                    "relationship_type": edge.get("relationship_type", ""),
                    "status": edge.get("status", ""),
                    "direction": edge.get("direction", ""),
                    "effective_from": edge.get("effective_from", ""),
                    "rationale": edge.get("rationale", ""),
                    "provenance": edge.get("provenance") or {},
                    "resolution_status": (
                        "asserted_verified_active"
                        if relationship_is_verified_active(edge)
                        else "asserted_not_verified_or_inactive"
                    ),
                })

    function_by_component: dict[str, list[dict[str, Any]]] = defaultdict(list)
    function_edges_by_interface: dict[str, list[dict[str, Any]]] = defaultdict(list)
    function_record_count = 0
    orphan_function_targets: list[dict[str, str]] = []
    function_source_mismatches: list[dict[str, str]] = []
    if isf_root:
        isf_root = isf_root.resolve()
        for path, function in load_records(isf_root, FUNCTION_GLOB, "InformationSystemFunction"):
            function_record_count += 1
            function_id = str(function.get("id", ""))
            function_name = str(function.get("name", ""))
            for component_id in function.get("executing_components") or []:
                function_by_component[str(component_id)].append({
                    "function_id": function_id,
                    "function_name": function_name,
                    "function_record_path": path.relative_to(isf_root).as_posix(),
                    "association_type": "executing_component_context",
                    "authority_note": (
                        "This associates the function with a component. It does not "
                        "assert that the function uses or exposes this Integration Interface."
                    ),
                })
            for edge in function.get("relationships") or []:
                target_id = str(edge.get("target_id", ""))
                if str(edge.get("source_id", "")) != function_id:
                    function_source_mismatches.append({
                        "function_id": function_id,
                        "relationship_id": str(edge.get("id", "")),
                        "source_id": str(edge.get("source_id", "")),
                    })
                    continue
                if target_id not in by_id:
                    orphan_function_targets.append({
                        "function_id": function_id,
                        "relationship_id": str(edge.get("id", "")),
                        "target_id": target_id,
                        "record_path": path.relative_to(isf_root).as_posix(),
                    })
                if target_id in by_id:
                    function_edges_by_interface[target_id].append({
                        "function_id": function_id,
                        "function_name": function_name,
                        "function_record_path": path.relative_to(isf_root).as_posix(),
                        "relationship": edge,
                        "resolution_status": (
                            "asserted_verified_active" if relationship_is_verified_active(edge)
                            else "asserted_not_verified_or_inactive"
                        ),
                    })

    results = []
    missing_exposers = []
    for rid in sorted(by_id):
        if interface_id and rid != interface_id:
            continue
        path, record = by_id[rid]
        binding = record.get("service_binding") or record.get("component_binding") or {}
        binding_kind = "service" if record.get("service_binding") else (
            "component" if record.get("component_binding") else ""
        )
        source_id = str(binding.get("service_id") or binding.get("component_id") or "")
        source_snapshot = snapshots.get(
            "dea-catalog-information-system-services" if binding_kind == "service"
            else "dea-catalog-application-components" if binding_kind == "component"
            else ""
        ) or {}
        source_entry = source_snapshot.get(source_id)
        exposure_edges = sorted(
            exposures_by_interface.get(rid, []),
            key=lambda edge: str(edge.get("id", "")),
        )
        resolved_exposers = []
        for edge in exposure_edges:
            edge_source = str(edge.get("source_id", ""))
            edge_kind = (
                "service" if edge_source.startswith("dea:information-system-service-")
                else "component" if edge_source.startswith("dea:information-system-component-")
                else "other"
            )
            source_catalogue = (
                "dea-catalog-information-system-services" if edge_kind == "service"
                else "dea-catalog-application-components" if edge_kind == "component"
                else ""
            )
            source_data = (snapshots.get(source_catalogue) or {}).get(edge_source)
            resolved_exposers.append({
                "source_id": edge_source,
                "source_type": edge_kind,
                "source_catalogue": source_catalogue,
                "source_name": (source_data or {}).get("name", ""),
                "source_file": (source_data or {}).get("source_file", ""),
                "snapshot_resolution": "resolved" if source_data else "unresolved",
                "relationship": edge,
            })
            if not source_data:
                missing_exposers.append({"interface_id": rid, "source_id": edge_source})

        api_assertions = sorted(
            api_by_interface.get(rid, []), key=lambda item: (item["api_id"], item["relationship_id"])
        )
        verified_api = [item for item in api_assertions
                        if item["resolution_status"] == "asserted_verified_active"]
        component_context = []
        for exposer in resolved_exposers:
            if exposer["source_type"] == "component":
                component_context.extend(function_by_component.get(exposer["source_id"], []))

        results.append({
            "interface_id": rid,
            "interface_name": record.get("name", ""),
            "interface_record_path": path.relative_to(root).as_posix(),
            "binding": {
                "type": binding_kind,
                "target_id": source_id,
                "binding_status": binding.get("binding_status", ""),
                "snapshot_resolution": "resolved" if source_entry else "unresolved",
                "source_name": (source_entry or {}).get("name", ""),
                "source_file": (source_entry or {}).get("source_file", ""),
            },
            "exposure_assertions": resolved_exposers,
            "api_specification": {
                "source_available": api_root is not None,
                "resolution_status": (
                    "asserted_verified_active" if verified_api
                    else "asserted_not_verified_or_inactive" if api_assertions
                    else "no_assertion_found_in_supplied_api_catalogue" if api_root
                    else "api_catalogue_not_supplied"
                ),
                "assertions": api_assertions,
            },
            "system_function_traceability": {
                "source_available": isf_root is not None,
                "explicit_interface_assertions": function_edges_by_interface.get(rid, []),
                "contextual_component_execution": sorted(
                    component_context, key=lambda item: (item["function_id"], item["function_record_path"])
                ),
                "interpretation": (
                    "Explicit typed function-to-interface assertions are reported separately. "
                    "Executing-component associations are contextual only and do not establish "
                    "a function-to-interface relationship."
                ),
            },
        })

    return {
        "schema": "dea.if.cross-catalogue-traceability.v1",
        "authority": {
            "interface_records": RECORD_GLOB,
            "exposure_relationships": str(REGISTRY_PATH),
            "exposer_resolution": str(SNAPSHOT_PATH),
            "status": "derived_read_only_projection",
            "ifi_repository_revision": git_revision(root),
            "iss_source_pin": pins.get("dea-catalog-information-system-services", ""),
            "isc_source_pin": pins.get("dea-catalog-application-components", ""),
            "api_catalogue": {
                "repository": "technehub-labs/dea-catalog-api-contracts",
                "revision": git_revision(api_root.resolve()) if api_root else "",
                "supplied": api_root is not None,
            },
            "isf_catalogue": {
                "repository": "technehub-labs/dea-catalog-system-functions",
                "revision": git_revision(isf_root.resolve()) if isf_root else "",
                "supplied": isf_root is not None,
            },
        },
        "scope": {"interface_id": interface_id or "", "interface_count": len(results)},
        "source_counts": {
            "api_records_scanned": api_record_count,
            "information_system_function_records_scanned": function_record_count,
        },
        "counts": {
            "interfaces_with_exposure_assertions": sum(bool(item["exposure_assertions"]) for item in results),
            "exposure_assertion_count": sum(len(item["exposure_assertions"]) for item in results),
            "api_specification_assertions": sum(len(item["api_specification"]["assertions"]) for item in results),
            "verified_active_api_specifications": sum(
                sum(assertion["resolution_status"] == "asserted_verified_active"
                    for assertion in item["api_specification"]["assertions"])
                for item in results
            ),
            "interfaces_without_api_assertion": sum(
                item["api_specification"]["resolution_status"] == "no_assertion_found_in_supplied_api_catalogue"
                for item in results
            ),
            "explicit_function_interface_assertions": sum(
                len(item["system_function_traceability"]["explicit_interface_assertions"])
                for item in results
            ),
            "contextual_function_component_associations": sum(
                len(item["system_function_traceability"]["contextual_component_execution"])
                for item in results
            ),
        },
        "integrity_observations": {
            "exposer_ids_not_resolved_by_pinned_snapshots": missing_exposers,
            "api_specification_targets_not_in_ifi_catalogue": orphan_api_targets,
            "api_relationship_source_mismatches": api_source_mismatches,
            "function_relationship_targets_not_in_ifi_catalogue": orphan_function_targets,
            "function_relationship_source_mismatches": function_source_mismatches,
        },
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="Integration Interface catalogue checkout")
    parser.add_argument("--api-root", type=Path,
                        help="local dea-catalog-api-contracts checkout")
    parser.add_argument("--isf-root", type=Path,
                        help="local dea-catalog-system-functions checkout")
    parser.add_argument("--id", help="exact canonical Integration Interface ID")
    parser.add_argument("--output", type=Path, help="write JSON to this path")
    args = parser.parse_args()

    try:
        result = build_report(args.root, args.api_root, args.isf_root, args.id)
        payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload, encoding="utf-8", newline="")
        else:
            sys.stdout.write(payload)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
