# CloudEnterpriseAgent


## Composed model

`CloudEnterpriseAgent` matches at least one of the following types. The first matching value is stored in its `actual_instance` attribute.

- [AgentResponse](AgentResponse.md)
- [EnterpriseAgent](EnterpriseAgent.md)

## Example

```python
from thousandeyes_sdk.agents.models.cloud_enterprise_agent import CloudEnterpriseAgent
from thousandeyes_sdk.agents.models.agent_response import AgentResponse

# Replace with a JSON object for CloudEnterpriseAgent that includes all required properties
json = "{}"
# create an instance of CloudEnterpriseAgent from a JSON string
cloud_enterprise_agent_instance = CloudEnterpriseAgent.from_json(json)
# print the JSON string representation of the object
print(cloud_enterprise_agent_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(cloud_enterprise_agent_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(cloud_enterprise_agent_instance.actual_instance, AgentResponse):
    print(cloud_enterprise_agent_instance.actual_instance.ip_addresses)
# wrap an instance of one of the types listed above
cloud_enterprise_agent_wrapped = CloudEnterpriseAgent(actual_instance=cloud_enterprise_agent_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
cloud_enterprise_agent_dict = cloud_enterprise_agent_instance.to_dict()
# create an instance of CloudEnterpriseAgent from a dict
cloud_enterprise_agent_from_dict = CloudEnterpriseAgent.from_dict(cloud_enterprise_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


