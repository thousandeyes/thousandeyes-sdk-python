# OpenTelemetryBasicAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The authentication method. |
**username** | **str** |  |
**password** | **str** | The password. Returned as *****. Use ***** to retain the current password when updating. |

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_basic_authentication import OpenTelemetryBasicAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryBasicAuthentication from a JSON string
open_telemetry_basic_authentication_instance = OpenTelemetryBasicAuthentication.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryBasicAuthentication.to_json())

# convert the object into a dict
open_telemetry_basic_authentication_dict = open_telemetry_basic_authentication_instance.to_dict()
# create an instance of OpenTelemetryBasicAuthentication from a dict
open_telemetry_basic_authentication_from_dict = OpenTelemetryBasicAuthentication.from_dict(open_telemetry_basic_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
