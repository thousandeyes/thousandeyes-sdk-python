# OpenTelemetryConnectorAuthentication

The authentication settings. Custom Authorization headers take precedence. Masked values retain the corresponding secret when the authentication method is unchanged.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | The authentication method. |
**username** | **str** |  |
**password** | **str** | The password. Returned as *****. Use ***** to retain the current password when updating. |
**token** | **str** | The bearer token. Returned as *****. Use ***** to retain the current token when updating. |
**oauth_client_id** | **str** |  |
**oauth_client_secret** | **str** | The client secret. Returned as *****. Use ***** to retain the current secret when updating. |
**oauth_token_url** | **str** | The OAuth token URL. Supports HTTP and HTTPS. |
**scope** | **str** | Space-separated OAuth scopes. | [optional]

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
