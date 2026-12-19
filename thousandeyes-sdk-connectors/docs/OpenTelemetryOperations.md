# OpenTelemetryOperations

A list of OpenTelemetry operations.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[OpenTelemetryOperation]**](OpenTelemetryOperation.md) |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_operations import OpenTelemetryOperations

# Replace with a JSON object for OpenTelemetryOperations that includes all required properties
json = "{}"
# create an instance of OpenTelemetryOperations from a JSON string
open_telemetry_operations_instance = OpenTelemetryOperations.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_operations_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_operations_dict = open_telemetry_operations_instance.to_dict()
# create an instance of OpenTelemetryOperations from a dict
open_telemetry_operations_from_dict = OpenTelemetryOperations.from_dict(open_telemetry_operations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
