# EndpointUserProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_name** | **str** |  | 
**user_principal_name** | **str** |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_user_profile import EndpointUserProfile

# Replace with a JSON object for EndpointUserProfile that includes all required properties
json = "{}"
# create an instance of EndpointUserProfile from a JSON string
endpoint_user_profile_instance = EndpointUserProfile.from_json(json)
# print the JSON string representation of the object
print(endpoint_user_profile_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_user_profile_dict = endpoint_user_profile_instance.to_dict()
# create an instance of EndpointUserProfile from a dict
endpoint_user_profile_from_dict = EndpointUserProfile.from_dict(endpoint_user_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


