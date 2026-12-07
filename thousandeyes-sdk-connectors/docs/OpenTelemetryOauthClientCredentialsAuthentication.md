# OpenTelemetryOauthClientCredentialsAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | Configured authentication method. |
**oauth_client_id** | **str** |  |
**oauth_client_secret** | **str** | Client secret; returned masked. On same-type update, ***** retains the stored secret. |
**oauth_token_url** | **str** | OAuth token endpoint. Existing Connector URL validation accepts HTTP or HTTPS. |
**scope** | **str** | Optional space-separated OAuth scopes. | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_oauth_client_credentials_authentication import OpenTelemetryOauthClientCredentialsAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryOauthClientCredentialsAuthentication from a JSON string
open_telemetry_oauth_client_credentials_authentication_instance = OpenTelemetryOauthClientCredentialsAuthentication.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryOauthClientCredentialsAuthentication.to_json())

# convert the object into a dict
open_telemetry_oauth_client_credentials_authentication_dict = open_telemetry_oauth_client_credentials_authentication_instance.to_dict()
# create an instance of OpenTelemetryOauthClientCredentialsAuthentication from a dict
open_telemetry_oauth_client_credentials_authentication_from_dict = OpenTelemetryOauthClientCredentialsAuthentication.from_dict(open_telemetry_oauth_client_credentials_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
