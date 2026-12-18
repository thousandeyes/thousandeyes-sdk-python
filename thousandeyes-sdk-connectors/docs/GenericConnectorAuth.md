# GenericConnectorAuth


## Composed model

`GenericConnectorAuth` is one of the following types. The value is stored in its `actual_instance` attribute.

- [BasicAuthentication](BasicAuthentication.md)
- [BearerTokenAuthentication](BearerTokenAuthentication.md)
- [OtherTokenAuthentication](OtherTokenAuthentication.md)
- [OauthCodeAuthentication](OauthCodeAuthentication.md)
- [OauthClientCredentialsAuthentication](OauthClientCredentialsAuthentication.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.generic_connector_auth import GenericConnectorAuth
from thousandeyes_sdk.connectors.models.basic_authentication import BasicAuthentication

# Replace with a JSON object for GenericConnectorAuth that includes all required properties
json = "{}"
# create an instance of GenericConnectorAuth from a JSON string
generic_connector_auth_instance = GenericConnectorAuth.from_json(json)
# print the JSON string representation of the object
print(generic_connector_auth_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(generic_connector_auth_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(generic_connector_auth_instance.actual_instance, BasicAuthentication):
    print(generic_connector_auth_instance.actual_instance.username)
# wrap an instance of one of the types listed above
generic_connector_auth_wrapped = GenericConnectorAuth(actual_instance=generic_connector_auth_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
generic_connector_auth_dict = generic_connector_auth_instance.to_dict()
# create an instance of GenericConnectorAuth from a dict
generic_connector_auth_from_dict = GenericConnectorAuth.from_dict(generic_connector_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


