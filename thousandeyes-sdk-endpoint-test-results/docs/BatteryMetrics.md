# BatteryMetrics

Battery metrics for the endpoint agent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**battery_health_normalized_percent** | **float** | Battery health as a normalized percentage (0-1). | [optional] 
**battery_level** | [**BatteryLevel**](BatteryLevel.md) |  | 
**battery_level_normalized_percent** | **float** | Battery level as a normalized percentage (0-1). | 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.battery_metrics import BatteryMetrics

# Replace with a JSON object for BatteryMetrics that includes all required properties
json = "{}"
# create an instance of BatteryMetrics from a JSON string
battery_metrics_instance = BatteryMetrics.from_json(json)
# print the JSON string representation of the object
print(battery_metrics_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
battery_metrics_dict = battery_metrics_instance.to_dict()
# create an instance of BatteryMetrics from a dict
battery_metrics_from_dict = BatteryMetrics.from_dict(battery_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


