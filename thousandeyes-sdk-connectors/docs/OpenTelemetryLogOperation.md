# OpenTelemetryLogOperation


## Composed model

`OpenTelemetryLogOperation` is one of the following types. The value is stored in its `actual_instance` attribute.

- [OpenTelemetryLogV2Operation](OpenTelemetryLogV2Operation.md)

The `dataModelVersion` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_operation import OpenTelemetryLogOperation

# Replace with a JSON object for OpenTelemetryLogOperation that includes all required properties
json = "{}"
# create an instance of OpenTelemetryLogOperation from a JSON string
open_telemetry_log_operation_instance = OpenTelemetryLogOperation.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_log_operation_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(open_telemetry_log_operation_instance.actual_instance).__name__)
# wrap an instance of one of the types listed above
open_telemetry_log_operation_wrapped = OpenTelemetryLogOperation(actual_instance=open_telemetry_log_operation_instance.actual_instance)

# convert the object into a dict
open_telemetry_log_operation_dict = open_telemetry_log_operation_instance.to_dict()
# create an instance of OpenTelemetryLogOperation from a dict
open_telemetry_log_operation_from_dict = OpenTelemetryLogOperation.from_dict(open_telemetry_log_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
