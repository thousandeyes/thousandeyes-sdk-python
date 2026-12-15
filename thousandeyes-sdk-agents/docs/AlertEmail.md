# AlertEmail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | Message used for email notification. | [optional] 
**recipients** | **List[str]** | List of recipients emails that will be notified. | [optional] 

## Example

```python
from thousandeyes_sdk.agents.models.alert_email import AlertEmail

# Replace with a JSON object for AlertEmail that includes all required properties
json = "{}"
# create an instance of AlertEmail from a JSON string
alert_email_instance = AlertEmail.from_json(json)
# print the JSON string representation of the object
print(alert_email_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
alert_email_dict = alert_email_instance.to_dict()
# create an instance of AlertEmail from a dict
alert_email_from_dict = AlertEmail.from_dict(alert_email_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


