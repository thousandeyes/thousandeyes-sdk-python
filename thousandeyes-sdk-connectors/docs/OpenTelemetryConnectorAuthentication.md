# OpenTelemetryConnectorAuthentication

The authentication settings. Custom Authorization headers take precedence. Masked values retain the corresponding secret when the authentication method is unchanged.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**username** | **str** |  |
**password** | **str** |  |
**type** | [**AuthenticationType**](AuthenticationType.md) |  |
**token** | **str** |  |
**oauth_client_id** | **str** |  |
**oauth_token_url** | **str** |  |
**oauth_client_secret** | **str** |  |
**scope** | **str** |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_connector_authentication import OpenTelemetryConnectorAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryConnectorAuthentication from a JSON string
open_telemetry_connector_authentication_instance = OpenTelemetryConnectorAuthentication.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryConnectorAuthentication.to_json())

# convert the object into a dict
open_telemetry_connector_authentication_dict = open_telemetry_connector_authentication_instance.to_dict()
# create an instance of OpenTelemetryConnectorAuthentication from a dict
open_telemetry_connector_authentication_from_dict = OpenTelemetryConnectorAuthentication.from_dict(open_telemetry_connector_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
