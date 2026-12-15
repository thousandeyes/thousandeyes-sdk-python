# DashboardScheduleCustomRepeatNot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repeat_unit** | [**DashboardScheduleNonWeeklyCustomRepeatUnit**](DashboardScheduleNonWeeklyCustomRepeatUnit.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_custom_repeat_not import DashboardScheduleCustomRepeatNot

# Replace with a JSON object for DashboardScheduleCustomRepeatNot that includes all required properties
json = "{}"
# create an instance of DashboardScheduleCustomRepeatNot from a JSON string
dashboard_schedule_custom_repeat_not_instance = DashboardScheduleCustomRepeatNot.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_custom_repeat_not_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
dashboard_schedule_custom_repeat_not_dict = dashboard_schedule_custom_repeat_not_instance.to_dict()
# create an instance of DashboardScheduleCustomRepeatNot from a dict
dashboard_schedule_custom_repeat_not_from_dict = DashboardScheduleCustomRepeatNot.from_dict(dashboard_schedule_custom_repeat_not_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


