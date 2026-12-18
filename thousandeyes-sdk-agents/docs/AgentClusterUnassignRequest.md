# AgentClusterUnassignRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**members** | **List[str]** | Contains list of member IDs. (get &#x60;memberId&#x60; from &#x60;/agents/{agentId}&#x60; operation) | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.agent_cluster_unassign_request import AgentClusterUnassignRequest

# Replace with a JSON object for AgentClusterUnassignRequest that includes all required properties
json = "{}"
# create an instance of AgentClusterUnassignRequest from a JSON string
agent_cluster_unassign_request_instance = AgentClusterUnassignRequest.from_json(json)
# print the JSON string representation of the object
print(agent_cluster_unassign_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
agent_cluster_unassign_request_dict = agent_cluster_unassign_request_instance.to_dict()
# create an instance of AgentClusterUnassignRequest from a dict
agent_cluster_unassign_request_from_dict = AgentClusterUnassignRequest.from_dict(agent_cluster_unassign_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


