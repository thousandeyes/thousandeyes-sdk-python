# AgentDetails


## Composed model

`AgentDetails` is one of the following types. The value is stored in its `actual_instance` attribute.

- [CloudAgentDetail](CloudAgentDetail.md)
- [EnterpriseAgentDetail](EnterpriseAgentDetail.md)
- [EnterpriseAgentClusterDetail](EnterpriseAgentClusterDetail.md)

The `agentType` property determines which type is used.

## Example

```python
from thousandeyes_sdk.agents.models.agent_details import AgentDetails
from thousandeyes_sdk.agents.models.cloud_agent_detail import CloudAgentDetail

# Replace with a JSON object for AgentDetails that includes all required properties
json = "{}"
# create an instance of AgentDetails from a JSON string
agent_details_instance = AgentDetails.from_json(json)
# print the JSON string representation of the object
print(agent_details_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(agent_details_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(agent_details_instance.actual_instance, CloudAgentDetail):
    print(agent_details_instance.actual_instance.ip_addresses)
# wrap an instance of one of the types listed above
agent_details_wrapped = AgentDetails(actual_instance=agent_details_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
agent_details_dict = agent_details_instance.to_dict()
# create an instance of AgentDetails from a dict
agent_details_from_dict = AgentDetails.from_dict(agent_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


