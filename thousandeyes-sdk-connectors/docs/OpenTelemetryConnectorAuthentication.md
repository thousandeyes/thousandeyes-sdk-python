# OpenTelemetryConnectorAuthentication

The authentication settings. Masked values retain the corresponding secret when the authentication method is unchanged.

## Composed model

`OpenTelemetryConnectorAuthentication` is one of the following types. The value is stored in its `actual_instance` attribute.

- [BasicAuthentication](BasicAuthentication.md)
- [BearerTokenAuthentication](BearerTokenAuthentication.md)
- [OauthClientCredentialsAuthentication](OauthClientCredentialsAuthentication.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_connector_authentication import OpenTelemetryConnectorAuthentication
from thousandeyes_sdk.connectors.models.basic_authentication import BasicAuthentication

# Replace with a JSON object for OpenTelemetryConnectorAuthentication that includes all required properties
json = "{}"
# create an instance of OpenTelemetryConnectorAuthentication from a JSON string
open_telemetry_connector_authentication_instance = OpenTelemetryConnectorAuthentication.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_connector_authentication_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(open_telemetry_connector_authentication_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(open_telemetry_connector_authentication_instance.actual_instance, BasicAuthentication):
    print(open_telemetry_connector_authentication_instance.actual_instance.username)
# wrap an instance of one of the types listed above
open_telemetry_connector_authentication_wrapped = OpenTelemetryConnectorAuthentication(actual_instance=open_telemetry_connector_authentication_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_connector_authentication_dict = open_telemetry_connector_authentication_instance.to_dict()
# create an instance of OpenTelemetryConnectorAuthentication from a dict
open_telemetry_connector_authentication_from_dict = OpenTelemetryConnectorAuthentication.from_dict(open_telemetry_connector_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
