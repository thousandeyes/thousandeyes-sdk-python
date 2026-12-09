# OpenTelemetryLogV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryLogV2Source]**](OpenTelemetryLogV2Source.md) | The sources to export. At least one source is required. |
**selectors** | [**OpenTelemetrySelectors**](OpenTelemetrySelectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_input import OpenTelemetryLogV2Input

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryLogV2Input from a JSON string
open_telemetry_log_v2_input_instance = OpenTelemetryLogV2Input.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryLogV2Input.to_json())

# convert the object into a dict
open_telemetry_log_v2_input_dict = open_telemetry_log_v2_input_instance.to_dict()
# create an instance of OpenTelemetryLogV2Input from a dict
open_telemetry_log_v2_input_from_dict = OpenTelemetryLogV2Input.from_dict(open_telemetry_log_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
