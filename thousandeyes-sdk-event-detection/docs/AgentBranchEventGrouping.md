# AgentBranchEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**asn** | **int** | AS number of the agent&#39;s network (for agent-branch events). | [optional] [readonly] 
**asn_city** | **str** | City associated with the agent&#39;s AS (for agent-branch events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.agent_branch_event_grouping import AgentBranchEventGrouping

# Replace with a JSON object for AgentBranchEventGrouping that includes all required properties
json = "{}"
# create an instance of AgentBranchEventGrouping from a JSON string
agent_branch_event_grouping_instance = AgentBranchEventGrouping.from_json(json)
# print the JSON string representation of the object
print(agent_branch_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
agent_branch_event_grouping_dict = agent_branch_event_grouping_instance.to_dict()
# create an instance of AgentBranchEventGrouping from a dict
agent_branch_event_grouping_from_dict = AgentBranchEventGrouping.from_dict(agent_branch_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


