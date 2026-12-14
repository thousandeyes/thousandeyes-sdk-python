# OpenTelemetryTraceV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryTraceV2Source]**](OpenTelemetryTraceV2Source.md) | The sources to export. At least one source is required. har and netpath use networkAppSyntheticsTests. |
**selectors** | [**OpenTelemetryTraceV2Selectors**](OpenTelemetryTraceV2Selectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_v2_input import OpenTelemetryTraceV2Input

# Replace with a JSON object for OpenTelemetryTraceV2Input that includes all required properties
json = "{}"
# create an instance of OpenTelemetryTraceV2Input from a JSON string
open_telemetry_trace_v2_input_instance = OpenTelemetryTraceV2Input.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_trace_v2_input_instance.to_json())

# convert the object into a dict
open_telemetry_trace_v2_input_dict = open_telemetry_trace_v2_input_instance.to_dict()
# create an instance of OpenTelemetryTraceV2Input from a dict
open_telemetry_trace_v2_input_from_dict = OpenTelemetryTraceV2Input.from_dict(open_telemetry_trace_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
