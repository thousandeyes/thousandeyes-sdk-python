# AgentThresholdFilters

All filters are applied based on the conditional operator (and/or).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filters** | [**List[AgentThresholdFilter]**](AgentThresholdFilter.md) |  | [optional] 
**conditional_operator** | [**ConditionalOperator**](ConditionalOperator.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.agent_threshold_filters import AgentThresholdFilters

# Replace with a JSON object for AgentThresholdFilters that includes all required properties
json = "{}"
# create an instance of AgentThresholdFilters from a JSON string
agent_threshold_filters_instance = AgentThresholdFilters.from_json(json)
# print the JSON string representation of the object
print(agent_threshold_filters_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
agent_threshold_filters_dict = agent_threshold_filters_instance.to_dict()
# create an instance of AgentThresholdFilters from a dict
agent_threshold_filters_from_dict = AgentThresholdFilters.from_dict(agent_threshold_filters_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


