# OpenTelemetryTestSelectors

Selects tests by ID or by any matching tag. Empty selections match no tests.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**test_ids** | **List[str]** |  | [optional]
**tag_ids** | **List[str]** |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_test_selectors import OpenTelemetryTestSelectors

# Replace with a JSON object for OpenTelemetryTestSelectors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryTestSelectors from a JSON string
open_telemetry_test_selectors_instance = OpenTelemetryTestSelectors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_test_selectors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_test_selectors_dict = open_telemetry_test_selectors_instance.to_dict()
# create an instance of OpenTelemetryTestSelectors from a dict
open_telemetry_test_selectors_from_dict = OpenTelemetryTestSelectors.from_dict(open_telemetry_test_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
