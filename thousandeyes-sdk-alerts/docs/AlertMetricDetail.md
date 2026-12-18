# AlertMetricDetail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**end** | [**EndAlertMetrics**](EndAlertMetrics.md) |  | [optional] 
**id** | **str** | Unique metric detail id. | [optional] 
**name** | **str** | Geolocation of the alert. | [optional] 
**start** | [**StartAlertMetrics**](StartAlertMetrics.md) |  | [optional] 
**state** | [**State**](State.md) |  | [optional] 
**type** | **str** | Type of the alert metric. | [optional] 

## Example

```python
from thousandeyes_sdk.alerts.models.alert_metric_detail import AlertMetricDetail

# Replace with a JSON object for AlertMetricDetail that includes all required properties
json = "{}"
# create an instance of AlertMetricDetail from a JSON string
alert_metric_detail_instance = AlertMetricDetail.from_json(json)
# print the JSON string representation of the object
print(alert_metric_detail_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
alert_metric_detail_dict = alert_metric_detail_instance.to_dict()
# create an instance of AlertMetricDetail from a dict
alert_metric_detail_from_dict = AlertMetricDetail.from_dict(alert_metric_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


