# OpenTelemetryConnectorAuthentication

Optional configured authentication. Omit on create for no configured method. Custom Authorization headers take precedence for delivery, matched case-insensitively. Existing public Connector validation and masked-secret update semantics apply; omission is not a secret-preservation token.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Configured authentication method. |
**username** | **str** |  |
**password** | **str** | Password; returned masked. On same-type update, ***** retains the stored secret. Supply a literal to replace it. |
**token** | **str** | Bearer token; returned masked. On same-type update, ***** retains the stored secret. |
**oauth_client_id** | **str** |  |
**oauth_client_secret** | **str** | Client secret; returned masked. On same-type update, ***** retains the stored secret. |
**oauth_token_url** | **str** | OAuth token endpoint. Existing Connector URL validation accepts HTTP or HTTPS. |
**scope** | **str** | Optional space-separated OAuth scopes. | [optional]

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
