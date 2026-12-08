#!/usr/bin/env python3
"""Query Integration Interface records using canonical catalogue fields.

This is a local, read-only query interface. It reads the governed YAML records
and relationship registry; it does not call remote services or mutate data.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml

RECORD_GLOB = "entities/v1-alpha/interfaces/**/interface.yaml"
REGISTRY_PATH = Path("relationships/v1-alpha/relationships.yaml")
SNAPSHOT_PATH = Path("docs/is-semantic-architecture/target-id-snapshots.yaml")


def load_mapping(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def classification_tag(record: dict[str, Any], prefix: str) -> str:
    values = [
        tag[len(prefix):] for tag in record.get("tags", [])
        if isinstance(tag, str) and tag.startswith(prefix)
    ]
    return values[0] if len(values) == 1 else ""


def record_binding(record: dict[str, Any]) -> tuple[str, str]:
    service = record.get("service_binding") or {}
    component = record.get("component_binding") or {}
    if service:
        return "service", str(service.get("service_id", ""))
    if component:
        return "component", str(component.get("component_id", ""))
    return "", ""


def query_catalogue(root: Path, args: argparse.Namespace) -> dict[str, Any]:
    record_paths = sorted(root.glob(RECORD_GLOB))
    registry = load_mapping(root / REGISTRY_PATH)
    snapshot = load_mapping(root / SNAPSHOT_PATH)
    relationships = registry.get("relationships") or []
    if not isinstance(relationships, list):
        raise ValueError(f"{REGISTRY_PATH}: relationships must be a list")

    by_target: dict[str, list[dict[str, Any]]] = {}
    for edge in relationships:
        by_target.setdefault(str(edge.get("target_id", "")), []).append(edge)

    matches: list[dict[str, Any]] = []
    for path in record_paths:
        record = load_mapping(path)
        rid = str(record.get("id", ""))
        bind_type, bind_id = record_binding(record)
        edges = by_target.get(rid, [])
        system_class = classification_tag(record, "system-class:")
        approval = str((record.get("governance") or {}).get("approval_status", ""))

        if args.id and rid != args.id:
            continue
        if args.text:
            haystack = " ".join((rid, str(record.get("name", "")),
                                 str(record.get("description", "")))).casefold()
            if args.text.casefold() not in haystack:
                continue
        if args.system_class and system_class != args.system_class:
            continue
        if args.interface_kind and record.get("interface_kind") != args.interface_kind:
            continue
        if args.consumer_class and record.get("consumer_class") != args.consumer_class:
            continue
        if args.interaction_pattern and record.get("interaction_pattern") != args.interaction_pattern:
            continue
        if args.lifecycle_status and record.get("lifecycle_status") != args.lifecycle_status:
            continue
        if args.approval_status and approval != args.approval_status:
            continue
        if args.binding_type and bind_type != args.binding_type:
            continue
        if args.binding_id and bind_id != args.binding_id:
            continue
        if args.exposer_id and not any(
            edge.get("relationship_type") == "dea:exposes"
            and edge.get("source_id") == args.exposer_id for edge in edges
        ):
            continue
        if args.relationship_validity and not any(
            edge.get("relationship_type") == "dea:exposes"
            and edge.get("validity_status") == args.relationship_validity for edge in edges
        ):
            continue

        matches.append({
            "id": rid,
            "name": record.get("name", ""),
            "record_path": path.relative_to(root).as_posix(),
            "classification": {
                "system_class": system_class,
                "interface_kind": record.get("interface_kind", ""),
                "consumer_class": record.get("consumer_class", ""),
                "interaction_pattern": record.get("interaction_pattern", ""),
            },
            "lifecycle_status": record.get("lifecycle_status", ""),
            "approval_status": approval,
            "binding": {
                "type": bind_type,
                "target_id": bind_id,
                "status": ((record.get("service_binding") or
                            record.get("component_binding") or {}).get("binding_status", "")),
            },
            "exposure_assertions": sorted(edges, key=lambda edge: str(edge.get("id", ""))),
            "record": record,
        })

    matches.sort(key=lambda item: item["id"])
    total = len(matches)
    if args.limit is not None:
        matches = matches[:args.limit]

    return {
        "schema": "dea.if.query-result.v1",
        "authority": {
            "records": RECORD_GLOB,
            "relationships": REGISTRY_PATH.as_posix(),
            "target_snapshots": SNAPSHOT_PATH.as_posix(),
            "status": "read_only_query_over_governed_sources",
            "iss_source_pin": (snapshot.get("pinned_commits") or {}).get(
                "dea-catalog-information-system-services", ""),
            "isc_source_pin": (snapshot.get("pinned_commits") or {}).get(
                "dea-catalog-application-components", ""),
        },
        "query": {
            "id": args.id,
            "text": args.text,
            "system_class": args.system_class,
            "interface_kind": args.interface_kind,
            "consumer_class": args.consumer_class,
            "interaction_pattern": args.interaction_pattern,
            "lifecycle_status": args.lifecycle_status,
            "approval_status": args.approval_status,
            "binding_type": args.binding_type,
            "binding_id": args.binding_id,
            "exposer_id": args.exposer_id,
            "relationship_validity": args.relationship_validity,
            "limit": args.limit,
        },
        "result_count": total,
        "returned_count": len(matches),
        "results": matches,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="catalogue checkout root (default: repository root)")
    parser.add_argument("--id", help="exact canonical Integration Interface ID")
    parser.add_argument("--text", help="case-insensitive substring in ID, name or description")
    parser.add_argument("--system-class", help="exact system-class tag value")
    parser.add_argument("--interface-kind", help="exact interface_kind value")
    parser.add_argument("--consumer-class", help="exact consumer_class value")
    parser.add_argument("--interaction-pattern", help="exact interaction_pattern value")
    parser.add_argument("--lifecycle-status", help="exact lifecycle_status value")
    parser.add_argument("--approval-status", help="exact governance.approval_status value")
    parser.add_argument("--binding-type", choices=("service", "component"))
    parser.add_argument("--binding-id", help="exact bound service or component ID")
    parser.add_argument("--exposer-id", help="exact source_id in a dea:exposes assertion")
    parser.add_argument("--relationship-validity", help="exact relationship validity_status")
    parser.add_argument("--limit", type=int, help="maximum number of returned records")
    parser.add_argument("--output", type=Path, help="write JSON to this path instead of standard output")
    args = parser.parse_args()

    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be a positive integer")

    try:
        result = query_catalogue(args.root.resolve(), args)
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
