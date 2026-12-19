# ApiMultiMetricColumnData

The data presented within a single column of a Multi-Metric table.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**column_id** | **str** | Identifier of the column. | [optional] 
**bin_size** | **int** | Duration of each bin. | [optional] 
**points** | [**List[ApiWidgetDataPoint]**](ApiWidgetDataPoint.md) |  | [optional] 
**status** | **str** | Message for not fully configured card or no data. | [optional] 
**alert_suppression_windows** | [**List[ApiDashboardAsw]**](ApiDashboardAsw.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_multi_metric_column_data import ApiMultiMetricColumnData

# Replace with a JSON object for ApiMultiMetricColumnData that includes all required properties
json = "{}"
# create an instance of ApiMultiMetricColumnData from a JSON string
api_multi_metric_column_data_instance = ApiMultiMetricColumnData.from_json(json)
# print the JSON string representation of the object
print(api_multi_metric_column_data_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_multi_metric_column_data_dict = api_multi_metric_column_data_instance.to_dict()
# create an instance of ApiMultiMetricColumnData from a dict
api_multi_metric_column_data_from_dict = ApiMultiMetricColumnData.from_dict(api_multi_metric_column_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


