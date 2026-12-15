# ApiWidgetFilterApiTestTableFilterKey


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filters** | [**List[ApiMultiSearchFilterApiTestTableFilterKey]**](ApiMultiSearchFilterApiTestTableFilterKey.md) |  | [optional] 
**type** | [**TestTableFilterType**](TestTableFilterType.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_widget_filter_api_test_table_filter_key import ApiWidgetFilterApiTestTableFilterKey

# Replace with a JSON object for ApiWidgetFilterApiTestTableFilterKey that includes all required properties
json = "{}"
# create an instance of ApiWidgetFilterApiTestTableFilterKey from a JSON string
api_widget_filter_api_test_table_filter_key_instance = ApiWidgetFilterApiTestTableFilterKey.from_json(json)
# print the JSON string representation of the object
print(api_widget_filter_api_test_table_filter_key_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
api_widget_filter_api_test_table_filter_key_dict = api_widget_filter_api_test_table_filter_key_instance.to_dict()
# create an instance of ApiWidgetFilterApiTestTableFilterKey from a dict
api_widget_filter_api_test_table_filter_key_from_dict = ApiWidgetFilterApiTestTableFilterKey.from_dict(api_widget_filter_api_test_table_filter_key_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


