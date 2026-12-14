"""Public selector fields follow the Operation signal and version."""
import json

import pytest
import thousandeyes_sdk.connectors.models as m


@pytest.mark.parametrize("variant,sources,fields", [
    ("MetricV1", ["test-result"], ["networkAppSyntheticsTests", "endpointExperienceTests"]),
    ("MetricV2", ["test-result", "local-network"], ["networkAppSyntheticsTests", "endpointExperienceTests", "endpointAgents"]),
    ("TraceV2", ["har"], ["networkAppSyntheticsTests"]),
])
def test_typed_selector_fields_and_roundtrip(variant, sources, fields):
    selector_type = getattr(m, "OpenTelemetry" + variant + "Selectors")
    input_type = getattr(m, "OpenTelemetry" + variant + "Input")
    assert [field.alias or name for name, field in selector_type.model_fields.items()] == fields
    selections = {field: {"tagIds": [], **({"testIds": ["12345"]} if field != "endpointAgents" else {})} for field in fields}
    value = input_type(sources=sources, selectors=selector_type(**selections))
    decoded = input_type.from_json(value.to_json())
    assert isinstance(decoded.selectors, selector_type)
    assert json.loads(decoded.to_json())["selectors"] == selections


def test_log_has_no_selector_field():
    assert set(m.OpenTelemetryLogV2Input.model_fields) == {"sources"}


@pytest.mark.parametrize("value", [None, {}, {"networkAppSyntheticsTests": None}, {"networkAppSyntheticsTests": {"testIds": []}}])
def test_nullable_and_empty_selectors(value):
    model = m.OpenTelemetryMetricV1Input.from_dict({"sources": ["test-result"], "selectors": value})
    encoded = json.loads(model.to_json())
    # Existing JSON serialization omits null groups. Both forms select nothing;
    # explicit empty lists must still survive.
    def without_nulls(item):
        if isinstance(item, dict):
            return {key: without_nulls(child) for key, child in item.items() if child is not None}
        return item
    if value is not None:
        assert without_nulls(encoded["selectors"]) == without_nulls(value)

