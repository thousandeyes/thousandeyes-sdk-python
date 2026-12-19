# EndRepeat

End repeat options.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | [**EndRepeatType**](EndRepeatType.md) |  | [optional] 
**count** | **int** | End repeat after number of occurrences, only valid with count type option. | [optional] 
**var_date** | **date** | End repeat after specific date, only valid with date type option (ISO date format). | [optional] 

## Example

```python
from thousandeyes_sdk.alerts.models.end_repeat import EndRepeat

# Replace with a JSON object for EndRepeat that includes all required properties
json = "{}"
# create an instance of EndRepeat from a JSON string
end_repeat_instance = EndRepeat.from_json(json)
# print the JSON string representation of the object
print(end_repeat_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
end_repeat_dict = end_repeat_instance.to_dict()
# create an instance of EndRepeat from a dict
end_repeat_from_dict = EndRepeat.from_dict(end_repeat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


