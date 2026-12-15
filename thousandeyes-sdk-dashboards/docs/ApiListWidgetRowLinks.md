# ApiListWidgetRowLinks

Links for a **List** widget row.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_list_widget_row_links import ApiListWidgetRowLinks

# Replace with a JSON object for ApiListWidgetRowLinks that includes all required properties
json = "{}"
# create an instance of ApiListWidgetRowLinks from a JSON string
api_list_widget_row_links_instance = ApiListWidgetRowLinks.from_json(json)
# print the JSON string representation of the object
print(api_list_widget_row_links_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
api_list_widget_row_links_dict = api_list_widget_row_links_instance.to_dict()
# create an instance of ApiListWidgetRowLinks from a dict
api_list_widget_row_links_from_dict = ApiListWidgetRowLinks.from_dict(api_list_widget_row_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


