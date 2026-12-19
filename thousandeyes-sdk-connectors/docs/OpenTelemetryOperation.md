# OpenTelemetryOperation

An OpenTelemetry operation. Updates replace writable settings; omitted or null optional settings are reset. Unknown and read-only input properties are ignored. Nonempty selectors that apply to no selected source return 400 Bad Request. Existing operations remain readable; a replacement must satisfy the current source and selector requirements. Partner-managed operations are read-only.

## Composed model

`OpenTelemetryOperation` is one of the following types. The value is stored in its `actual_instance` attribute.

- [OpenTelemetryMetricOperation](OpenTelemetryMetricOperation.md)
- [OpenTelemetryLogOperation](OpenTelemetryLogOperation.md)
- [OpenTelemetryTraceOperation](OpenTelemetryTraceOperation.md)

The `signal` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.connectors.models.open_telemetry_metric_operation import OpenTelemetryMetricOperation

# Replace with a JSON object for OpenTelemetryOperation that includes all required properties
json = "{}"
# create an instance of OpenTelemetryOperation from a JSON string
open_telemetry_operation_instance = OpenTelemetryOperation.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_operation_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(open_telemetry_operation_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(open_telemetry_operation_instance.actual_instance, OpenTelemetryMetricOperation):
    print(open_telemetry_operation_instance.actual_instance.id)
# wrap an instance of one of the types listed above
open_telemetry_operation_wrapped = OpenTelemetryOperation(actual_instance=open_telemetry_operation_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_operation_dict = open_telemetry_operation_instance.to_dict()
# create an instance of OpenTelemetryOperation from a dict
open_telemetry_operation_from_dict = OpenTelemetryOperation.from_dict(open_telemetry_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
