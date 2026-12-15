# DashboardScheduleCronSpecBaseNot


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repeat** | [**DashboardScheduleOneTimeRepeatType**](DashboardScheduleOneTimeRepeatType.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_cron_spec_base_not import DashboardScheduleCronSpecBaseNot

# Replace with a JSON object for DashboardScheduleCronSpecBaseNot that includes all required properties
json = "{}"
# create an instance of DashboardScheduleCronSpecBaseNot from a JSON string
dashboard_schedule_cron_spec_base_not_instance = DashboardScheduleCronSpecBaseNot.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_cron_spec_base_not_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
dashboard_schedule_cron_spec_base_not_dict = dashboard_schedule_cron_spec_base_not_instance.to_dict()
# create an instance of DashboardScheduleCronSpecBaseNot from a dict
dashboard_schedule_cron_spec_base_not_from_dict = DashboardScheduleCronSpecBaseNot.from_dict(dashboard_schedule_cron_spec_base_not_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


