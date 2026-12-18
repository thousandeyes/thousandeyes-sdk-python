# NotificationEmail

Email notifications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recipients** | **List[str]** | An array containing the email addresses to receive notifications. | [optional] 
**message** | **str** | Custom text included in alert email notifications sent to recipients. | [optional] 

## Example

```python
from thousandeyes_sdk.alerts.models.notification_email import NotificationEmail

# Replace with a JSON object for NotificationEmail that includes all required properties
json = "{}"
# create an instance of NotificationEmail from a JSON string
notification_email_instance = NotificationEmail.from_json(json)
# print the JSON string representation of the object
print(notification_email_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
notification_email_dict = notification_email_instance.to_dict()
# create an instance of NotificationEmail from a dict
notification_email_from_dict = NotificationEmail.from_dict(notification_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


