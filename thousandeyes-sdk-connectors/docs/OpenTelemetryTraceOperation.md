# OpenTelemetryTraceOperation


## Composed model

`OpenTelemetryTraceOperation` is one of the following types. The value is stored in its `actual_instance` attribute.

- [OpenTelemetryTraceV2Operation](OpenTelemetryTraceV2Operation.md)

The `dataModelVersion` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_operation import OpenTelemetryTraceOperation

# Replace with a JSON object for OpenTelemetryTraceOperation that includes all required properties
json = "{}"
# create an instance of OpenTelemetryTraceOperation from a JSON string
open_telemetry_trace_operation_instance = OpenTelemetryTraceOperation.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_trace_operation_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(open_telemetry_trace_operation_instance.actual_instance).__name__)
# wrap an instance of one of the types listed above
open_telemetry_trace_operation_wrapped = OpenTelemetryTraceOperation(actual_instance=open_telemetry_trace_operation_instance.actual_instance)

# convert the object into a dict
open_telemetry_trace_operation_dict = open_telemetry_trace_operation_instance.to_dict()
# create an instance of OpenTelemetryTraceOperation from a dict
open_telemetry_trace_operation_from_dict = OpenTelemetryTraceOperation.from_dict(open_telemetry_trace_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
