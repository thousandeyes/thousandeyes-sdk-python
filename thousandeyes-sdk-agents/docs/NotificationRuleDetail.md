# NotificationRuleDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule_id** | **str** | Agent notification rule ID | [optional] [readonly] 
**rule_name** | **str** | Name of the agent notification rule | [optional] 
**expression** | **str** | Expression of agent notification rule | [optional] 
**notify_on_clear** | **bool** | Send notification when notification clears | [optional] 
**is_default** | **bool** | Agent notification rule will be automatically included on all new Enterprise Agents. | [optional] 
**notifications** | [**AgentNotification**](AgentNotification.md) |  | [optional] 
**agents** | [**List[AgentResponse]**](AgentResponse.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.notification_rule_detail import NotificationRuleDetail

# Replace with a JSON object for NotificationRuleDetail that includes all required properties
json = "{}"
# create an instance of NotificationRuleDetail from a JSON string
notification_rule_detail_instance = NotificationRuleDetail.from_json(json)
# print the JSON string representation of the object
print(notification_rule_detail_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
notification_rule_detail_dict = notification_rule_detail_instance.to_dict()
# create an instance of NotificationRuleDetail from a dict
notification_rule_detail_from_dict = NotificationRuleDetail.from_dict(notification_rule_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


