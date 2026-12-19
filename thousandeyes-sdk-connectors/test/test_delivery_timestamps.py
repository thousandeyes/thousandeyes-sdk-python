"""Response timestamps retain native datetime values and millisecond precision."""
import json
from datetime import datetime

import pytest
import thousandeyes_sdk.connectors.models as m


@pytest.mark.parametrize("signal,version,source", [
    ("metric", "v1", "test-result"), ("metric", "v2", "test-result"),
    ("log", "v2", "activity-log"), ("trace", "v2", "har"),
])
@pytest.mark.parametrize("fields", [
    {}, {"lastSuccess": None, "lastFailure": None},
    {"lastSuccess": "2026-12-14T12:34:56Z", "lastFailure": "2026-12-14T11:22:33Z"},
    {"lastSuccess": "2026-12-14T12:34:56.789Z", "lastFailure": "2026-12-14T11:22:33.456Z"},
    {"lastSuccess": "2026-12-14T13:34:56.789+01:00", "lastFailure": "2026-12-14T06:22:33.456-05:00"},
])
def test_delivery_timestamps(signal, version, source, fields):
    expected = {"name": "timestamps", "enabled": False, "signal": signal,
                "dataModelVersion": version, "input": {"sources": [source]}, **fields}
    value = m.OpenTelemetryOperation.from_dict(expected)
    leaf = value.actual_instance.actual_instance
    actual = json.loads(value.to_json())
    assert actual["enabled"] is False
    for field, attribute in [("lastSuccess", "last_success"), ("lastFailure", "last_failure")]:
        got = getattr(leaf, attribute)
        if expected.get(field) is None:
            assert got is None
            continue
        instant = datetime.fromisoformat(expected[field].replace("Z", "+00:00"))
        assert isinstance(got, datetime) and got.tzinfo is not None and got == instant
        assert isinstance(actual[field], str)
        assert datetime.fromisoformat(actual[field].replace("Z", "+00:00")) == instant
        assert field not in leaf.to_dict()  # Read-only response values are omitted from requests.
