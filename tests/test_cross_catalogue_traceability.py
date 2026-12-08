from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from resolve_cross_catalogue import build_report


class CrossCatalogueTraceabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.ifi = self.base / "ifi"
        self.api = self.base / "api"
        self.isf = self.base / "isf"
        self._write(self.ifi / "entities/v1-alpha/interfaces/sample/interface.yaml", {
            "id": "dea:integration-interface-sample",
            "type": "IntegrationInterface",
            "name": "Sample Interface",
            "service_binding": {
                "service_id": "dea:information-system-service-sample",
                "binding_status": "bound",
            },
        })
        self._write(self.ifi / "relationships/v1-alpha/relationships.yaml", {
            "schema": "dea.if.relationship-registry.v1",
            "relationships": [{
                "id": "rel:sample-exposes",
                "source_id": "dea:information-system-service-sample",
                "relationship_type": "dea:exposes",
                "target_id": "dea:integration-interface-sample",
                "validity_status": "active",
            }],
        })
        self._write(self.ifi / "docs/is-semantic-architecture/target-id-snapshots.yaml", {
            "schema": "dea.if.target-id-snapshots.v1",
            "pinned_commits": {
                "dea-catalog-information-system-services": "iss-pin",
                "dea-catalog-application-components": "isc-pin",
            },
            "snapshots": {
                "dea-catalog-information-system-services": {
                    "dea:information-system-service-sample": {
                        "name": "Sample Service",
                        "source_file": "entities/sample/service.yaml",
                    },
                },
                "dea-catalog-application-components": {},
            },
        })

    def tearDown(self):
        self.temp.cleanup()

    def _write(self, path: Path, value: dict):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump(value, sort_keys=False), encoding="utf-8")

    def test_only_explicit_verified_api_specifies_assertion_is_resolved(self):
        self._write(self.api / "entities/v1-alpha/api-one/api.yaml", {
            "id": "dea:api-sample",
            "type": "API",
            "name": "Sample API Contract",
            "relationships": [{
                "id": "rel:api-sample-specifies",
                "source_id": "dea:api-sample",
                "target_id": "dea:integration-interface-sample",
                "relationship_type": "specifies",
                "status": "active",
                "provenance": {"verification_status": "verified"},
            }],
        })
        self._write(self.api / "entities/v1-alpha/api-two/api.yaml", {
            "id": "dea:api-sample-similar-name",
            "type": "API",
            "name": "Sample Interface API",
            "relationships": [],
        })

        report = build_report(self.ifi, api_root=self.api)
        item = report["results"][0]
        self.assertEqual(item["api_specification"]["resolution_status"], "asserted_verified_active")
        self.assertEqual(
            [edge["api_id"] for edge in item["api_specification"]["assertions"]],
            ["dea:api-sample"],
        )
        self.assertEqual(report["counts"]["verified_active_api_specifications"], 1)

    def test_function_execution_context_is_not_an_interface_assertion(self):
        component_id = "dea:information-system-component-sample"
        interface_id = "dea:integration-interface-component-sample"
        self._write(self.ifi / "entities/v1-alpha/interfaces/component/interface.yaml", {
            "id": interface_id,
            "type": "IntegrationInterface",
            "name": "Component Sample Interface",
            "component_binding": {"component_id": component_id, "binding_status": "bound"},
        })
        registry_path = self.ifi / "relationships/v1-alpha/relationships.yaml"
        registry = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
        registry["relationships"].append({
            "id": "rel:component-sample-exposes",
            "source_id": component_id,
            "relationship_type": "dea:exposes",
            "target_id": interface_id,
            "validity_status": "active",
        })
        self._write(registry_path, registry)
        snapshots_path = self.ifi / "docs/is-semantic-architecture/target-id-snapshots.yaml"
        snapshots = yaml.safe_load(snapshots_path.read_text(encoding="utf-8"))
        snapshots["snapshots"]["dea-catalog-application-components"][component_id] = {
            "name": "Sample Component",
            "source_file": "entities/sample/component.yaml",
        }
        self._write(snapshots_path, snapshots)
        self._write(self.isf / "entities/v1-alpha/functions/sample/function.yaml", {
            "id": "dea:information-system-function-sample",
            "type": "InformationSystemFunction",
            "name": "Sample Function",
            "executing_components": [component_id],
        })
        report = build_report(self.ifi, isf_root=self.isf)
        item = next(result for result in report["results"] if result["interface_id"] == interface_id)
        self.assertEqual(item["system_function_traceability"]["explicit_interface_assertions"], [])
        self.assertEqual(
            len(item["system_function_traceability"]["contextual_component_execution"]), 1
        )
        self.assertEqual(report["counts"]["explicit_function_interface_assertions"], 0)
        self.assertEqual(report["counts"]["contextual_function_component_associations"], 1)

    def test_explicit_typed_function_to_interface_relationship_is_reported(self):
        function_id = "dea:information-system-function-sample"
        self._write(self.isf / "entities/v1-alpha/functions/sample/function.yaml", {
            "id": function_id,
            "type": "InformationSystemFunction",
            "name": "Sample Function",
            "relationships": [{
                "id": "rel:function-sample-uses-interface",
                "source_id": function_id,
                "target_id": "dea:integration-interface-sample",
                "relationship_type": "uses",
                "status": "active",
                "provenance": {"verification_status": "verified"},
            }],
        })
        report = build_report(self.ifi, isf_root=self.isf)
        item = report["results"][0]
        edges = item["system_function_traceability"]["explicit_interface_assertions"]
        self.assertEqual(len(edges), 1)
        self.assertEqual(edges[0]["resolution_status"], "asserted_verified_active")

    def test_no_api_source_is_reported_as_not_supplied(self):
        report = build_report(self.ifi)
        self.assertEqual(
            report["results"][0]["api_specification"]["resolution_status"],
            "api_catalogue_not_supplied",
        )


if __name__ == "__main__":
    unittest.main()
