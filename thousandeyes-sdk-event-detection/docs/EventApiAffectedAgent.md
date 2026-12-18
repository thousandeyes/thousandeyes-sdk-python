# EventApiAffectedAgent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** | The ID of the virtual agent. | [optional] [readonly] 
**type** | [**EventAffectedAgentType**](EventAffectedAgentType.md) |  | [optional] 
**name** | **str** | The name of the agent as defined in settings. | [optional] [readonly] 
**location** | **str** | The name of the agent&#39;s location. | [optional] [readonly] 
**country_code** | **str** | The country code of the agent&#39;s location . | [optional] [readonly] 
**affected_target_ids** | **List[str]** | An array of unique target IDs that contributed data points which generated the signal for the event. | [optional] 
**affected_test_ids** | **List[str]** | An array of unique agent IDs that contributed data points which generated the signal for the event. | [optional] 
**links** | [**AgentLinks**](AgentLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.event_detection.models.event_api_affected_agent import EventApiAffectedAgent

# Replace with a JSON object for EventApiAffectedAgent that includes all required properties
json = "{}"
# create an instance of EventApiAffectedAgent from a JSON string
event_api_affected_agent_instance = EventApiAffectedAgent.from_json(json)
# print the JSON string representation of the object
print(event_api_affected_agent_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
event_api_affected_agent_dict = event_api_affected_agent_instance.to_dict()
# create an instance of EventApiAffectedAgent from a dict
event_api_affected_agent_from_dict = EventApiAffectedAgent.from_dict(event_api_affected_agent_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


