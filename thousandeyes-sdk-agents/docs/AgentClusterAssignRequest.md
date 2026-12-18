# AgentClusterAssignRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agents** | **List[str]** | Contains list of agent IDs (get &#x60;agentId&#x60; from &#x60;/agents&#x60; operation) | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.agent_cluster_assign_request import AgentClusterAssignRequest

# Replace with a JSON object for AgentClusterAssignRequest that includes all required properties
json = "{}"
# create an instance of AgentClusterAssignRequest from a JSON string
agent_cluster_assign_request_instance = AgentClusterAssignRequest.from_json(json)
# print the JSON string representation of the object
print(agent_cluster_assign_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
agent_cluster_assign_request_dict = agent_cluster_assign_request_instance.to_dict()
# create an instance of AgentClusterAssignRequest from a dict
agent_cluster_assign_request_from_dict = AgentClusterAssignRequest.from_dict(agent_cluster_assign_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


