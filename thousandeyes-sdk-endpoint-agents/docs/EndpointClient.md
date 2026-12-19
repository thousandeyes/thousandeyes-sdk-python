# EndpointClient

Information about the user who has the agent installed.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_profile** | [**EndpointUserProfile**](EndpointUserProfile.md) |  | [optional] 
**browser_extensions** | [**List[EndpointBrowserExtension]**](EndpointBrowserExtension.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_client import EndpointClient

# Replace with a JSON object for EndpointClient that includes all required properties
json = "{}"
# create an instance of EndpointClient from a JSON string
endpoint_client_instance = EndpointClient.from_json(json)
# print the JSON string representation of the object
print(endpoint_client_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_client_dict = endpoint_client_instance.to_dict()
# create an instance of EndpointClient from a dict
endpoint_client_from_dict = EndpointClient.from_dict(endpoint_client_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


