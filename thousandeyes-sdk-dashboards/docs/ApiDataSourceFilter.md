# ApiDataSourceFilter

List of different filter properties for a single datasource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter_id** | **str** | Data source property to filter by. | 
**values** | **List[str]** | Values to filter by based on the specified &#x60;filterId&#x60;. | 
**metric_ids** | **List[str]** | Dashboard metric associated with the filter property. | 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_data_source_filter import ApiDataSourceFilter

# Replace with a JSON object for ApiDataSourceFilter that includes all required properties
json = "{}"
# create an instance of ApiDataSourceFilter from a JSON string
api_data_source_filter_instance = ApiDataSourceFilter.from_json(json)
# print the JSON string representation of the object
print(api_data_source_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_data_source_filter_dict = api_data_source_filter_instance.to_dict()
# create an instance of ApiDataSourceFilter from a dict
api_data_source_filter_from_dict = ApiDataSourceFilter.from_dict(api_data_source_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


