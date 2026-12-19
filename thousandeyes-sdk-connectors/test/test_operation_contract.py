"""Handwritten regression coverage for the generated OpenTelemetry contract."""
import json
import pytest
import thousandeyes_sdk.connectors.models as m

@pytest.mark.parametrize("suffix,signal,version,source,metric,attribute", [
    ("MetricV1","metric","v1","test-result",m.V1MetricFilterName.HTTP_DOT_METRICS_DOT_AVAILABILITY,m.V1MetricAttributeFilterName.AGENT_DOT_NAME),
    ("MetricV2","metric","v2","test-result",m.V2MetricFilterName.HTTP_DOT_SERVER_DOT_REQUEST_DOT_DURATION,m.V2MetricAttributeFilterName.SERVER_DOT_ADDRESS),
    ("LogV2","log","v2","activity-log",None,m.V2LogAttributeFilterName.THOUSANDEYES_DOT_USER_DOT_EMAIL),
    ("TraceV2","trace","v2","har",None,m.V2TraceAttributeFilterName.CLOUD_DOT_PROVIDER),

])
def test_operation_variants(suffix, signal, version, source, metric, attribute):
    prefix = "OpenTelemetry" + suffix
    minimal = {"name": " leading", "enabled": False, "signal": signal,
               "dataModelVersion": version, "input": {"sources": [source]}}
    decoded = m.OpenTelemetryOperation.from_dict(minimal)
    leaf = decoded.actual_instance
    wrapper = getattr(m, "OpenTelemetry" + signal.title() + "Operation")
    assert isinstance(leaf, wrapper)
    leaf = leaf.actual_instance
    assert isinstance(leaf, getattr(m, prefix + "Operation"))
    assert decoded.to_dict()["enabled"] is False
    filters = getattr(m, prefix + "Filter")(
        attributes=getattr(m, prefix + "AttributesFilter")(exclude=[attribute]))
    if metric is not None:
        filters.metrics = getattr(m, prefix + "MetricsFilter")(exclude=[metric])
    if signal != "log":
        filters.test_types = m.OpenTelemetryTestTypesFilter(include=[m.TestType.HTTP_MINUS_SERVER])
    leaf.processors = getattr(m, prefix + "Processors")(filter=filters)
    built = m.OpenTelemetryOperation(wrapper(leaf))
    wire = json.loads(built.to_json())
    assert wire["processors"]["filter"]["attributes"]["exclude"] == [attribute.value]
    assert not {"testTypesFilter", "metricsFilter", "attributesFilter"} & wire["processors"]["filter"].keys()
    if metric is not None:
        assert wire["processors"]["filter"]["metrics"]["exclude"] == [metric.value]
    if signal != "log":
        assert wire["processors"]["filter"]["testTypes"]["include"] == [m.TestType.HTTP_MINUS_SERVER.value]
    assert wire["enabled"] is False
    roundtrip = m.OpenTelemetryOperation.from_dict(wire)
    # Nullable optional groups may serialize as null after decoding; both forms
    # have identical create/replacement semantics. Explicit [] must survive.
    def without_nulls(value):
        if isinstance(value, dict):
            return {k: without_nulls(v) for k, v in value.items() if v is not None}
        if isinstance(value, list):
            return [without_nulls(v) for v in value]
        return value
    assert without_nulls(roundtrip.to_dict()) == without_nulls(wire)

@pytest.mark.parametrize("auth", [
    {"type":"basic","username":"u","password":"p"},
    {"type":"bearer-token","token":"t"},
    {"type":"oauth-client-credentials","oauthClientId":"i","oauthClientSecret":"s","oauthTokenUrl":"https://auth.example.com/token","scope":"one two"},
])
def test_authentication_variants(auth):
    assert m.OpenTelemetryConnectorAuthentication.from_dict(auth).to_dict() == auth

@pytest.mark.parametrize("model,count", [
    (m.V1MetricFilterName, 33), (m.V2MetricFilterName, 77),
    (m.V1MetricAttributeFilterName, 53), (m.V2MetricAttributeFilterName, 86),
    (m.V2LogAttributeFilterName, 7), (m.V2TraceAttributeFilterName, 38),
])
def test_catalog_sizes(model, count):
    assert len(model) == count + 1  # ThousandEyes UNKNOWN fallback


def test_empty_lists_and_mixed_collection():
    payload = {"name":"x","enabled":False,"signal":"metric","dataModelVersion":"v2",
               "input":{"sources":["test-result"],"selectors":{}},
               "processors":{"filter":{"testTypes":{"include":[]},
                                         "metrics":{"exclude":[]},
                                         "attributes":{"exclude":[]}}}}
    decoded = m.OpenTelemetryOperation.from_dict(payload)
    filters = decoded.to_dict()["processors"]["filter"]
    assert filters["testTypes"]["include"] == []
    assert filters["metrics"]["exclude"] == []
    assert filters["attributes"]["exclude"] == []
    items = [payload, {"name":"log","enabled":False,"signal":"log","dataModelVersion":"v2",
                       "input":{"sources":["activity-log"]}}]
    result = m.OpenTelemetryOperations.from_dict({"items":items})
    assert len(result.items) == 2
    assert isinstance(result.items[0].actual_instance, m.OpenTelemetryMetricOperation)
    assert isinstance(result.items[1].actual_instance, m.OpenTelemetryLogOperation)
    assert isinstance(result.items[1].actual_instance.actual_instance, m.OpenTelemetryLogV2Operation)

@pytest.mark.parametrize("signal,version,sources", [
    ("metric", "v1", []), ("metric", "v2", []),
    ("trace", "v2", []), ("log", "v2", ["activity-log"]),
])
def test_source_policy_roundtrip(signal, version, sources):
    value = m.OpenTelemetryOperation.from_dict({"name": "empty", "enabled": False,
        "signal": signal, "dataModelVersion": version, "input": {"sources": sources}})
    assert value.to_dict()["input"]["sources"] == sources
