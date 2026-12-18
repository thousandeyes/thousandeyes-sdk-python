# AlertSuppressionWindows

Alert suppression windows.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alert_suppression_windows** | [**List[AlertSuppressionWindow]**](AlertSuppressionWindow.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.alerts.models.alert_suppression_windows import AlertSuppressionWindows

# Replace with a JSON object for AlertSuppressionWindows that includes all required properties
json = "{}"
# create an instance of AlertSuppressionWindows from a JSON string
alert_suppression_windows_instance = AlertSuppressionWindows.from_json(json)
# print the JSON string representation of the object
print(alert_suppression_windows_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
alert_suppression_windows_dict = alert_suppression_windows_instance.to_dict()
# create an instance of AlertSuppressionWindows from a dict
alert_suppression_windows_from_dict = AlertSuppressionWindows.from_dict(alert_suppression_windows_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


