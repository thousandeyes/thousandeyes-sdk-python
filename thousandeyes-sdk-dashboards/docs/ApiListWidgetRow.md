# ApiListWidgetRow

A row in a **List** widget. Property names are dimension display labels mapped to their values for that row.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**links** | [**ApiListWidgetRowLinks**](ApiListWidgetRowLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_list_widget_row import ApiListWidgetRow

# Replace with a JSON object for ApiListWidgetRow that includes all required properties
json = "{}"
# create an instance of ApiListWidgetRow from a JSON string
api_list_widget_row_instance = ApiListWidgetRow.from_json(json)
# print the JSON string representation of the object
print(api_list_widget_row_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_list_widget_row_dict = api_list_widget_row_instance.to_dict()
# create an instance of ApiListWidgetRow from a dict
api_list_widget_row_from_dict = ApiListWidgetRow.from_dict(api_list_widget_row_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


