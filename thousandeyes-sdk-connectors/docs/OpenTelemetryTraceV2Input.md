# OpenTelemetryTraceV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryTraceV2Source]**](OpenTelemetryTraceV2Source.md) | The sources to export. An empty list exports no data. har and netpath use networkAppSyntheticsTests. Nonempty test selections require either source. |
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

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_trace_v2_input_dict = open_telemetry_trace_v2_input_instance.to_dict()
# create an instance of OpenTelemetryTraceV2Input from a dict
open_telemetry_trace_v2_input_from_dict = OpenTelemetryTraceV2Input.from_dict(open_telemetry_trace_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
