# OpenTelemetryMetricOperation


## Composed model

`OpenTelemetryMetricOperation` is one of the following types. The value is stored in its `actual_instance` attribute.

- [OpenTelemetryMetricV1Operation](OpenTelemetryMetricV1Operation.md)
- [OpenTelemetryMetricV2Operation](OpenTelemetryMetricV2Operation.md)

The `dataModelVersion` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_operation import OpenTelemetryMetricOperation
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_operation import OpenTelemetryMetricV1Operation

# Replace with a JSON object for OpenTelemetryMetricOperation that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricOperation from a JSON string
open_telemetry_metric_operation_instance = OpenTelemetryMetricOperation.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_operation_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(open_telemetry_metric_operation_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(open_telemetry_metric_operation_instance.actual_instance, OpenTelemetryMetricV1Operation):
    print(open_telemetry_metric_operation_instance.actual_instance.id)
# wrap an instance of one of the types listed above
open_telemetry_metric_operation_wrapped = OpenTelemetryMetricOperation(actual_instance=open_telemetry_metric_operation_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_operation_dict = open_telemetry_metric_operation_instance.to_dict()
# create an instance of OpenTelemetryMetricOperation from a dict
open_telemetry_metric_operation_from_dict = OpenTelemetryMetricOperation.from_dict(open_telemetry_metric_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
