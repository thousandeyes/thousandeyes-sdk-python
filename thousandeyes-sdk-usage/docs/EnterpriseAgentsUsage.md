# EnterpriseAgentsUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**breakdowns** | [**List[EnterpriseAgentUnitsByTestOwnerAccountGroup]**](EnterpriseAgentUnitsByTestOwnerAccountGroup.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.enterprise_agents_usage import EnterpriseAgentsUsage

# Replace with a JSON object for EnterpriseAgentsUsage that includes all required properties
json = "{}"
# create an instance of EnterpriseAgentsUsage from a JSON string
enterprise_agents_usage_instance = EnterpriseAgentsUsage.from_json(json)
# print the JSON string representation of the object
print(enterprise_agents_usage_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
enterprise_agents_usage_dict = enterprise_agents_usage_instance.to_dict()
# create an instance of EnterpriseAgentsUsage from a dict
enterprise_agents_usage_from_dict = EnterpriseAgentsUsage.from_dict(enterprise_agents_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


