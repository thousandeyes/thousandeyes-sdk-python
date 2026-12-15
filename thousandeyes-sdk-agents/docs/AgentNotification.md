# AgentNotification

Alert notification object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | [**AlertEmail**](AlertEmail.md) |  | [optional] 
**third_party** | [**List[AlertIntegrationBase]**](AlertIntegrationBase.md) |  | [optional] 
**webhook** | [**List[AlertIntegrationBase]**](AlertIntegrationBase.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.agent_notification import AgentNotification

# Replace with a JSON object for AgentNotification that includes all required properties
json = "{}"
# create an instance of AgentNotification from a JSON string
agent_notification_instance = AgentNotification.from_json(json)
# print the JSON string representation of the object
print(agent_notification_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
agent_notification_dict = agent_notification_instance.to_dict()
# create an instance of AgentNotification from a dict
agent_notification_from_dict = AgentNotification.from_dict(agent_notification_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


