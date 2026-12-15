# ListNotificationRulesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_alert_rules** | [**List[NotificationRule]**](NotificationRule.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.list_notification_rules_response import ListNotificationRulesResponse

# Replace with a JSON object for ListNotificationRulesResponse that includes all required properties
json = "{}"
# create an instance of ListNotificationRulesResponse from a JSON string
list_notification_rules_response_instance = ListNotificationRulesResponse.from_json(json)
# print the JSON string representation of the object
print(list_notification_rules_response_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
list_notification_rules_response_dict = list_notification_rules_response_instance.to_dict()
# create an instance of ListNotificationRulesResponse from a dict
list_notification_rules_response_from_dict = ListNotificationRulesResponse.from_dict(list_notification_rules_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


