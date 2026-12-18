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

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
enterprise_agents_usage_dict = enterprise_agents_usage_instance.to_dict()
# create an instance of EnterpriseAgentsUsage from a dict
enterprise_agents_usage_from_dict = EnterpriseAgentsUsage.from_dict(enterprise_agents_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


