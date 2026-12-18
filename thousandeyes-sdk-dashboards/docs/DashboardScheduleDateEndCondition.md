# DashboardScheduleDateEndCondition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**end_condition_type** | **str** | Identifies a schedule that ends on a specified date. | 
**value** | **int** | Unix timestamp in seconds when the recurrence ends. | 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_date_end_condition import DashboardScheduleDateEndCondition

# Replace with a JSON object for DashboardScheduleDateEndCondition that includes all required properties
json = "{}"
# create an instance of DashboardScheduleDateEndCondition from a JSON string
dashboard_schedule_date_end_condition_instance = DashboardScheduleDateEndCondition.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_date_end_condition_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_schedule_date_end_condition_dict = dashboard_schedule_date_end_condition_instance.to_dict()
# create an instance of DashboardScheduleDateEndCondition from a dict
dashboard_schedule_date_end_condition_from_dict = DashboardScheduleDateEndCondition.from_dict(dashboard_schedule_date_end_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


