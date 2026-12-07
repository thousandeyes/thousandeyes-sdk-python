# OpenTelemetryTestSelectors

Within this test domain, explicit IDs and tests matching any supplied tag are combined and deduplicated. Empty selections select no tests. Omitted/null lists are empty on create and replacement PUT.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**test_ids** | **List[str]** |  | [optional]
**tag_ids** | **List[str]** |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_test_selectors import OpenTelemetryTestSelectors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryTestSelectors from a JSON string
open_telemetry_test_selectors_instance = OpenTelemetryTestSelectors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryTestSelectors.to_json())

# convert the object into a dict
open_telemetry_test_selectors_dict = open_telemetry_test_selectors_instance.to_dict()
# create an instance of OpenTelemetryTestSelectors from a dict
open_telemetry_test_selectors_from_dict = OpenTelemetryTestSelectors.from_dict(open_telemetry_test_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
