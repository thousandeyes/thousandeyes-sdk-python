# OpenTelemetryTestTypesFilter

Shared test-type allowlist across CEA and Endpoint test domains. Applies to test-result metrics and HAR traces. It does not filter netpath traces in this release. Omitted, null or empty inclusion means no type restriction; it does not select additional tests.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**include** | [**List[TestType]**](TestType.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_test_types_filter import OpenTelemetryTestTypesFilter

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryTestTypesFilter from a JSON string
open_telemetry_test_types_filter_instance = OpenTelemetryTestTypesFilter.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryTestTypesFilter.to_json())

# convert the object into a dict
open_telemetry_test_types_filter_dict = open_telemetry_test_types_filter_instance.to_dict()
# create an instance of OpenTelemetryTestTypesFilter from a dict
open_telemetry_test_types_filter_from_dict = OpenTelemetryTestTypesFilter.from_dict(open_telemetry_test_types_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
