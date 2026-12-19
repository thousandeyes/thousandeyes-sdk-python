"""Association GET/PUT compatibility through the generated client and real HTTP transport."""
import importlib
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import pytest
from thousandeyes_sdk.core.api_client import ApiClient
from thousandeyes_sdk.core.configuration import Configuration
import thousandeyes_sdk.connectors.models as m

CASES = [{'id': 'getOperationConnectors', 'method': 'GET', 'actualPath': '/operations/opentelemetry/resource-id/connectors', 'field': 'connectors', 'type': 'splunk-hec', 'resourcePath': '/connectors/splunk-hec/assigned-id', 'pythonClass': 'OperationConnectorsApi', 'pythonModule': 'operation_connectors_api', 'pythonMethod': 'get_operation_connectors'}, {'id': 'setOperationConnectors', 'method': 'PUT', 'actualPath': '/operations/opentelemetry/resource-id/connectors', 'field': 'connectors', 'type': 'splunk-hec', 'resourcePath': '/connectors/splunk-hec/assigned-id', 'pythonClass': 'OperationConnectorsApi', 'pythonModule': 'operation_connectors_api', 'pythonMethod': 'set_operation_connectors'}, {'id': 'getPanoramaConnectorOperations', 'method': 'GET', 'actualPath': '/connectors/panorama/resource-id/operations', 'field': 'operations', 'type': 'agent', 'resourcePath': None, 'pythonClass': 'PanoramaConnectorsApi', 'pythonModule': 'panorama_connectors_api', 'pythonMethod': 'get_panorama_connector_operations'}, {'id': 'setPanoramaConnectorOperations', 'method': 'PUT', 'actualPath': '/connectors/panorama/resource-id/operations', 'field': 'operations', 'type': 'agent', 'resourcePath': None, 'pythonClass': 'PanoramaConnectorsApi', 'pythonModule': 'panorama_connectors_api', 'pythonMethod': 'set_panorama_connector_operations'}, {'id': 'listGenericConnectorOperations', 'method': 'GET', 'actualPath': '/connectors/generic/resource-id/operations', 'field': 'operations', 'type': 'webhook', 'resourcePath': '/operations/webhooks/assigned-id', 'pythonClass': 'GenericConnectorsApi', 'pythonModule': 'generic_connectors_api', 'pythonMethod': 'list_generic_connector_operations'}, {'id': 'setGenericConnectorOperations', 'method': 'PUT', 'actualPath': '/connectors/generic/resource-id/operations', 'field': 'operations', 'type': 'webhook', 'resourcePath': '/operations/webhooks/assigned-id', 'pythonClass': 'GenericConnectorsApi', 'pythonModule': 'generic_connectors_api', 'pythonMethod': 'set_generic_connector_operations'}, {'id': 'getConjurConnectorOperations', 'method': 'GET', 'actualPath': '/connectors/conjur/resource-id/operations', 'field': 'operations', 'type': 'credential-vault', 'resourcePath': '/operations/credential-vault/assigned-id', 'pythonClass': 'CyberArkConjurConnectorsApi', 'pythonModule': 'cyber_ark_conjur_connectors_api', 'pythonMethod': 'get_conjur_connector_operations'}, {'id': 'setConjurConnectorOperations', 'method': 'PUT', 'actualPath': '/connectors/conjur/resource-id/operations', 'field': 'operations', 'type': 'credential-vault', 'resourcePath': '/operations/credential-vault/assigned-id', 'pythonClass': 'CyberArkConjurConnectorsApi', 'pythonModule': 'cyber_ark_conjur_connectors_api', 'pythonMethod': 'set_conjur_connector_operations'}, {'id': 'listOpenTelemetryConnectorOperations', 'method': 'GET', 'actualPath': '/connectors/opentelemetry/resource-id/operations', 'field': 'operations', 'type': 'opentelemetry', 'resourcePath': '/operations/opentelemetry/assigned-id', 'pythonClass': 'OpenTelemetryConnectorsApi', 'pythonModule': 'open_telemetry_connectors_api', 'pythonMethod': 'list_open_telemetry_connector_operations'}, {'id': 'setOpenTelemetryConnectorOperations', 'method': 'PUT', 'actualPath': '/connectors/opentelemetry/resource-id/operations', 'field': 'operations', 'type': 'opentelemetry', 'resourcePath': '/operations/opentelemetry/assigned-id', 'pythonClass': 'OpenTelemetryConnectorsApi', 'pythonModule': 'open_telemetry_connectors_api', 'pythonMethod': 'set_open_telemetry_connector_operations'}, {'id': 'listSplunkHecConnectorOperations', 'method': 'GET', 'actualPath': '/connectors/splunk-hec/resource-id/operations', 'field': 'operations', 'type': 'opentelemetry', 'resourcePath': '/operations/opentelemetry/assigned-id', 'pythonClass': 'SplunkHECConnectorsApi', 'pythonModule': 'splunk_hec_connectors_api', 'pythonMethod': 'list_splunk_hec_connector_operations'}, {'id': 'setSplunkHecConnectorOperations', 'method': 'PUT', 'actualPath': '/connectors/splunk-hec/resource-id/operations', 'field': 'operations', 'type': 'opentelemetry', 'resourcePath': '/operations/opentelemetry/assigned-id', 'pythonClass': 'SplunkHECConnectorsApi', 'pythonModule': 'splunk_hec_connectors_api', 'pythonMethod': 'set_splunk_hec_connector_operations'}]

@pytest.mark.parametrize("case", CASES, ids=lambda c: c["id"])
@pytest.mark.parametrize("state", ["enriched", "legacy", "empty"])
def test_association_references(case, state):
    ids = [] if state == "empty" else ["assigned-id"]
    payload = {"items": ids}
    if state != "legacy":
        links = {"self": {"href": "https://api.thousandeyes.com/v7" + case["resourcePath"]}} if case["resourcePath"] else {}
        payload[case["field"]] = [] if state == "empty" else [{"id": "assigned-id", "type": case["type"], "_links": links}]
    seen = []
    class Handler(BaseHTTPRequestHandler):
        def handle_request(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            seen.append((self.command, self.path.split("?", 1)[0], json.loads(body) if body else None))
            self.send_response(200)
            self.send_header("Content-Type", "application/hal+json")
            self.end_headers()
            self.wfile.write(json.dumps(payload).encode())
        do_GET = handle_request
        do_PUT = handle_request
        def log_message(self, *args):
            pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    try:
        with ApiClient(Configuration(host=f"http://127.0.0.1:{server.server_port}", access_token="test-token")) as client:
            module = importlib.import_module("thousandeyes_sdk.connectors.api." + case["pythonModule"])
            api = getattr(module, case["pythonClass"])(client)
            args = {"id": "resource-id"}
            if case["field"] == "connectors":
                args["type"] = "opentelemetry"
            if case["method"] == "PUT":
                args["request_body"] = ids
            if case["id"] == "setConjurConnectorOperations":
                args["confirm_disabled_objects"] = False
            result = getattr(api, case["pythonMethod"])(**args)
        assert seen == [(case["method"], case["actualPath"], ids if case["method"] == "PUT" else None)]
        expected = m.ConnectorAssignments if case["field"] == "connectors" else m.OperationAssignments
        reference = m.ConnectorReference if case["field"] == "connectors" else m.OperationReference
        assert isinstance(result, expected)
        assert result.items == ids
        if state == "enriched":
            ref = getattr(result, case["field"])[0]
            assert isinstance(ref, reference)
            assert ref.id == "assigned-id" and ref.type == case["type"]
            # Empty link objects may omit an absent self property after serialization.
            if case["resourcePath"]:
                assert ref.links.var_self.href == payload[case["field"]][0]["_links"]["self"]["href"]
        elif state == "empty":
            assert getattr(result, case["field"]) == []
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
