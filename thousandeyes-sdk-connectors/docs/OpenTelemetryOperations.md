# OpenTelemetryOperations

Complete accessible account-group collection, including disabled and unassociated Operations. Unpaginated; no continuation links.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[OpenTelemetryOperation]**](OpenTelemetryOperation.md) |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_operations import OpenTelemetryOperations

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryOperations from a JSON string
open_telemetry_operations_instance = OpenTelemetryOperations.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryOperations.to_json())

# convert the object into a dict
open_telemetry_operations_dict = open_telemetry_operations_instance.to_dict()
# create an instance of OpenTelemetryOperations from a dict
open_telemetry_operations_from_dict = OpenTelemetryOperations.from_dict(open_telemetry_operations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
