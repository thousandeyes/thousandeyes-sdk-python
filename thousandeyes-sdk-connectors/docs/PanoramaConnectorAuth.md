# PanoramaConnectorAuth

Authentication configuration for the Panorama connector.

## Composed model

`PanoramaConnectorAuth` is one of the following types. The value is stored in its `actual_instance` attribute.

- [PanoramaTokenAuthentication](PanoramaTokenAuthentication.md)
- [PanoramaKeyGenAuthentication](PanoramaKeyGenAuthentication.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.connectors.models.panorama_connector_auth import PanoramaConnectorAuth

# Replace with a JSON object for PanoramaConnectorAuth that includes all required properties
json = "{}"
# create an instance of PanoramaConnectorAuth from a JSON string
panorama_connector_auth_instance = PanoramaConnectorAuth.from_json(json)
# print the JSON string representation of the object
print(panorama_connector_auth_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(panorama_connector_auth_instance.actual_instance).__name__)
# wrap an instance of one of the types listed above
panorama_connector_auth_wrapped = PanoramaConnectorAuth(actual_instance=panorama_connector_auth_instance.actual_instance)

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
panorama_connector_auth_dict = panorama_connector_auth_instance.to_dict()
# create an instance of PanoramaConnectorAuth from a dict
panorama_connector_auth_from_dict = PanoramaConnectorAuth.from_dict(panorama_connector_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


