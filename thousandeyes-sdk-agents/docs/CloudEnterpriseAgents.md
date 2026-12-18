# CloudEnterpriseAgents


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agents** | [**List[CloudEnterpriseAgent]**](CloudEnterpriseAgent.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.cloud_enterprise_agents import CloudEnterpriseAgents

# Replace with a JSON object for CloudEnterpriseAgents that includes all required properties
json = "{}"
# create an instance of CloudEnterpriseAgents from a JSON string
cloud_enterprise_agents_instance = CloudEnterpriseAgents.from_json(json)
# print the JSON string representation of the object
print(cloud_enterprise_agents_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
cloud_enterprise_agents_dict = cloud_enterprise_agents_instance.to_dict()
# create an instance of CloudEnterpriseAgents from a dict
cloud_enterprise_agents_from_dict = CloudEnterpriseAgents.from_dict(cloud_enterprise_agents_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


