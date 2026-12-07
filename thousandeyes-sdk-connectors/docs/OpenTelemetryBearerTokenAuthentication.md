# OpenTelemetryBearerTokenAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Configured authentication method. |
**token** | **str** | Bearer token; returned masked. On same-type update, ***** retains the stored secret. |

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_bearer_token_authentication import OpenTelemetryBearerTokenAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryBearerTokenAuthentication from a JSON string
open_telemetry_bearer_token_authentication_instance = OpenTelemetryBearerTokenAuthentication.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryBearerTokenAuthentication.to_json())

# convert the object into a dict
open_telemetry_bearer_token_authentication_dict = open_telemetry_bearer_token_authentication_instance.to_dict()
# create an instance of OpenTelemetryBearerTokenAuthentication from a dict
open_telemetry_bearer_token_authentication_from_dict = OpenTelemetryBearerTokenAuthentication.from_dict(open_telemetry_bearer_token_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
