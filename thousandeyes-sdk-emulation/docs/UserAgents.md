# UserAgents


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_agents** | [**List[UserAgent]**](UserAgent.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.emulation.models.user_agents import UserAgents

# Replace with a JSON object for UserAgents that includes all required properties
json = "{}"
# create an instance of UserAgents from a JSON string
user_agents_instance = UserAgents.from_json(json)
# print the JSON string representation of the object
print(user_agents_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
user_agents_dict = user_agents_instance.to_dict()
# create an instance of UserAgents from a dict
user_agents_from_dict = UserAgents.from_dict(user_agents_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


