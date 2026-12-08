#!/usr/bin/env python3
"""Build reproducible, non-authoritative analytical views of the IF catalogue.

The source records, relationship registry and pinned target snapshots remain
authoritative. This script reads them locally and emits a profile (JSON) or a
joined interface-to-exposer projection (CSV). It performs no network access.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parent.parent
RECORD_GLOB = "entities/v1-alpha/interfaces/**/interface.yaml"
REGISTRY_PATH = Path("relationships/v1-alpha/relationships.yaml")
SNAPSHOT_PATH = Path("docs/is-semantic-architecture/target-id-snapshots.yaml")

ISS_KEY = "dea-catalog-information-system-services"
ISC_KEY = "dea-catalog-application-components"

CSV_FIELDS = [
    "interface_id", "interface_name", "record_path", "system_class",
    "interface_kind", "consumer_class", "interaction_pattern",
    "lifecycle_status", "approval_status", "binding_type", "binding_id",
    "binding_status", "relationship_id", "relationship_type",
    "relationship_validity", "relationship_effective_version",
    "exposer_id", "exposer_catalogue", "relationship_provenance",
    "iss_source_pin", "isc_source_pin",
]


def load_yaml(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def load_inputs(root: Path) -> tuple[list[tuple[Path, dict]], list[dict], dict]:
    record_paths = sorted(root.glob(RECORD_GLOB))
    records = [(path, load_yaml(path)) for path in record_paths]
    registry = load_yaml(root / REGISTRY_PATH)
    snapshot = load_yaml(root / SNAPSHOT_PATH)
    relationships = registry.get("relationships") or []
    if not isinstance(relationships, list):
        raise ValueError(f"{REGISTRY_PATH}: relationships must be a list")
    return records, relationships, snapshot


def tag_value(record: dict, prefix: str) -> str:
    values = [
        tag[len(prefix):] for tag in record.get("tags", [])
        if isinstance(tag, str) and tag.startswith(prefix)
    ]
    return values[0] if len(values) == 1 else ""


def binding(record: dict) -> tuple[str, str, str]:
    service = record.get("service_binding") or {}
    component = record.get("component_binding") or {}
    if service:
        return "service", service.get("service_id", ""), service.get("binding_status", "")
    if component:
        return "component", component.get("component_id", ""), component.get("binding_status", "")
    return "", "", ""


def distributions(records: list[tuple[Path, dict]], field: str) -> dict[str, int]:
    return dict(sorted(Counter(str(record.get(field) or "<missing>")
                               for _, record in records).items()))


def analyse(records: list[tuple[Path, dict]], relationships: list[dict],
            snapshot: dict) -> dict[str, Any]:
    by_id: dict[str, dict] = {}
    duplicate_ids: list[str] = []
    for path, record in records:
        rid = record.get("id", "")
        if rid in by_id:
            duplicate_ids.append(rid)
        by_id[rid] = {"path": str(path), "record": record}

    edges_by_target: dict[str, list[dict]] = defaultdict(list)
    edge_ids: set[str] = set()
    duplicate_edge_ids: list[str] = []
    unknown_targets: list[str] = []
    binding_mismatches: list[str] = []
    unsupported_types: Counter[str] = Counter()
    source_counts: Counter[str] = Counter()
    validity_counts: Counter[str] = Counter()

    for edge in relationships:
        eid = edge.get("id", "")
        if eid in edge_ids:
            duplicate_edge_ids.append(eid)
        edge_ids.add(eid)
        target = edge.get("target_id", "")
        source = edge.get("source_id", "")
        rel_type = edge.get("relationship_type", "")
        edges_by_target[target].append(edge)
        validity_counts[str(edge.get("validity_status") or "<missing>")] += 1
        if rel_type != "dea:exposes":
            unsupported_types[rel_type or "<missing>"] += 1
        if target not in by_id:
            unknown_targets.append(eid or target)
        source_kind = ("service" if source.startswith("dea:information-system-service-")
                       else "component" if source.startswith("dea:information-system-component-")
                       else "other")
        source_counts[source_kind] += 1
        if target in by_id:
            record = by_id[target]["record"]
            bind_type, bind_id, _ = binding(record)
            if bind_id != source or bind_type != source_kind:
                binding_mismatches.append(eid or target)

    no_edge_records = sorted(rid for rid in by_id if not edges_by_target.get(rid))
    multiple_edge_records = sorted(rid for rid, edges in edges_by_target.items()
                                   if rid in by_id and len(edges) > 1)

    iss_pin = (snapshot.get("pinned_commits") or {}).get(ISS_KEY, "")
    isc_pin = (snapshot.get("pinned_commits") or {}).get(ISC_KEY, "")
    binding_counts = Counter()
    binding_status_counts = Counter()
    unresolved_bindings: list[str] = []
    snapshots = snapshot.get("snapshots") or {}
    iss_ids = snapshots.get(ISS_KEY) or {}
    isc_ids = snapshots.get(ISC_KEY) or {}
    for _, record in records:
        kind, target_id, status = binding(record)
        binding_counts[kind or "<missing>"] += 1
        binding_status_counts[status or "<missing>"] += 1
        target_ids = iss_ids if kind == "service" else isc_ids if kind == "component" else {}
        if target_id and target_id not in target_ids:
            unresolved_bindings.append(f"{record.get('id', '')} -> {target_id}")

    return {
        "schema": "dea.if.catalogue-analysis.v1",
        "authority": {
            "records": "entities/v1-alpha/interfaces/**/interface.yaml",
            "relationships": str(REGISTRY_PATH),
            "target_snapshots": str(SNAPSHOT_PATH),
            "status": "derived_non_authoritative",
            "iss_source_pin": iss_pin,
            "isc_source_pin": isc_pin,
        },
        "counts": {
            "interface_records": len(records),
            "unique_interface_ids": len(by_id),
            "relationship_assertions": len(relationships),
            "service_originating_assertions": source_counts.get("service", 0),
            "component_originating_assertions": source_counts.get("component", 0),
            "other_originating_assertions": source_counts.get("other", 0),
            "interfaces_without_exposure_assertion": len(no_edge_records),
            "interfaces_with_multiple_exposure_assertions": len(multiple_edge_records),
        },
        "distributions": {
            "interface_kind": distributions(records, "interface_kind"),
            "consumer_class": distributions(records, "consumer_class"),
            "interaction_pattern": distributions(records, "interaction_pattern"),
            "lifecycle_status": distributions(records, "lifecycle_status"),
            "approval_status": dict(sorted(Counter(
                str((record.get("governance") or {}).get("approval_status") or "<missing>")
                for _, record in records).items())),
            "binding_type": dict(sorted(binding_counts.items())),
            "binding_status": dict(sorted(binding_status_counts.items())),
            "relationship_validity": dict(sorted(validity_counts.items())),
        },
        "integrity_observations": {
            "duplicate_interface_ids": sorted(set(duplicate_ids)),
            "duplicate_relationship_ids": sorted(set(duplicate_edge_ids)),
            "relationship_targets_not_in_catalogue": sorted(unknown_targets),
            "relationship_binding_mismatches": sorted(binding_mismatches),
            "relationship_types_other_than_dea_exposes": dict(sorted(unsupported_types.items())),
            "binding_targets_not_in_pinned_snapshots": sorted(unresolved_bindings),
            "interfaces_without_exposure_assertion": no_edge_records,
            "interfaces_with_multiple_exposure_assertions": multiple_edge_records,
        },
    }


def projection_rows(records: list[tuple[Path, dict]], relationships: list[dict],
                    snapshot: dict) -> list[dict[str, str]]:
    edges_by_target: dict[str, list[dict]] = defaultdict(list)
    for edge in relationships:
        edges_by_target[edge.get("target_id", "")].append(edge)
    pins = snapshot.get("pinned_commits") or {}
    rows: list[dict[str, str]] = []
    for path, record in records:
        bind_type, bind_id, bind_status = binding(record)
        edges = sorted(edges_by_target.get(record.get("id", ""), []),
                       key=lambda edge: edge.get("id", ""))
        if not edges:
            edges = [{}]
        for edge in edges:
            source = edge.get("source_id", "")
            rows.append({
                "interface_id": str(record.get("id", "")),
                "interface_name": str(record.get("name", "")),
                "record_path": path.relative_to(REPO).as_posix(),
                "system_class": tag_value(record, "system-class:"),
                "interface_kind": str(record.get("interface_kind", "")),
                "consumer_class": str(record.get("consumer_class", "")),
                "interaction_pattern": str(record.get("interaction_pattern", "")),
                "lifecycle_status": str(record.get("lifecycle_status", "")),
                "approval_status": str((record.get("governance") or {}).get("approval_status", "")),
                "binding_type": bind_type,
                "binding_id": bind_id,
                "binding_status": bind_status,
                "relationship_id": str(edge.get("id", "")),
                "relationship_type": str(edge.get("relationship_type", "")),
                "relationship_validity": str(edge.get("validity_status", "")),
                "relationship_effective_version": str(edge.get("effective_version", "")),
                "exposer_id": source,
                "exposer_catalogue": (
                    ISS_KEY if source.startswith("dea:information-system-service-")
                    else ISC_KEY if source.startswith("dea:information-system-component-")
                    else ""
                ),
                "relationship_provenance": str(edge.get("provenance", "")),
                "iss_source_pin": str(pins.get(ISS_KEY, "")),
                "isc_source_pin": str(pins.get(ISC_KEY, "")),
            })
    return rows


def main() -> int:
    global REPO
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO,
                        help="catalogue checkout root (default: repository root)")
    parser.add_argument("--format", choices=("json", "csv"), default="json",
                        help="JSON profile or CSV interface-to-exposer projection")
    parser.add_argument("--output", type=Path, default=None,
                        help="write to this path instead of standard output")
    args = parser.parse_args()

    root = args.root.resolve()
    REPO = root
    try:
        records, relationships, snapshot = load_inputs(root)
        if args.format == "json":
            payload = json.dumps(analyse(records, relationships, snapshot),
                                 indent=2, sort_keys=True) + "\n"
        else:
            import io
            buffer = io.StringIO(newline="")
            writer = csv.DictWriter(buffer, fieldnames=CSV_FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(projection_rows(records, relationships, snapshot))
            payload = buffer.getvalue()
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
