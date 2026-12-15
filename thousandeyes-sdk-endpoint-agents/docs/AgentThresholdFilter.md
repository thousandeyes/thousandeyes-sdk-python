# AgentThresholdFilter

The metric is filtered based on the threshold value and operator provided.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **float** | The threshold value. | [optional] 
**operator** | [**ThresholdFilterOperator**](ThresholdFilterOperator.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.agent_threshold_filter import AgentThresholdFilter

# Replace with a JSON object for AgentThresholdFilter that includes all required properties
json = "{}"
# create an instance of AgentThresholdFilter from a JSON string
agent_threshold_filter_instance = AgentThresholdFilter.from_json(json)
# print the JSON string representation of the object
print(agent_threshold_filter_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
agent_threshold_filter_dict = agent_threshold_filter_instance.to_dict()
# create an instance of AgentThresholdFilter from a dict
agent_threshold_filter_from_dict = AgentThresholdFilter.from_dict(agent_threshold_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


