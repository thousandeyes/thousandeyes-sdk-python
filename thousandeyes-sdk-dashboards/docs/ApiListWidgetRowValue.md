# ApiListWidgetRowValue

Dimension display label mapped to its value for this row.

## Composed model

`ApiListWidgetRowValue` is one of the following types. The value is stored in its `actual_instance` attribute.

- `str`
- `float`
- `bool`

## Example

```python
from thousandeyes_sdk.dashboards.models.api_list_widget_row_value import ApiListWidgetRowValue

# Replace with a JSON object for ApiListWidgetRowValue that includes all required properties
json = "{}"
# create an instance of ApiListWidgetRowValue from a JSON string
api_list_widget_row_value_instance = ApiListWidgetRowValue.from_json(json)
# print the JSON string representation of the object
print(api_list_widget_row_value_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(api_list_widget_row_value_instance.actual_instance).__name__)
# wrap an instance of one of the types listed above
api_list_widget_row_value_wrapped = ApiListWidgetRowValue(actual_instance=api_list_widget_row_value_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_list_widget_row_value_dict = api_list_widget_row_value_instance.to_dict()
# create an instance of ApiListWidgetRowValue from a dict
api_list_widget_row_value_from_dict = ApiListWidgetRowValue.from_dict(api_list_widget_row_value_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


