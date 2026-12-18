# DashboardScheduleCronSpecBase

Common properties for a dashboard snapshot schedule recurrence.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | Schedule start time as a Unix timestamp in seconds. | 
**zone_code** | **str** | An IANA time zone identifier used to interpret &#x60;startTime&#x60; and recurrence. For example, &#x60;America/Los_Angeles&#x60;. | 
**repeat** | [**DashboardScheduleRepeat**](DashboardScheduleRepeat.md) |  | 
**end_repeat** | [**DashboardScheduleEndCondition**](DashboardScheduleEndCondition.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_cron_spec_base import DashboardScheduleCronSpecBase

# Replace with a JSON object for DashboardScheduleCronSpecBase that includes all required properties
json = "{}"
# create an instance of DashboardScheduleCronSpecBase from a JSON string
dashboard_schedule_cron_spec_base_instance = DashboardScheduleCronSpecBase.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_cron_spec_base_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_schedule_cron_spec_base_dict = dashboard_schedule_cron_spec_base_instance.to_dict()
# create an instance of DashboardScheduleCronSpecBase from a dict
dashboard_schedule_cron_spec_base_from_dict = DashboardScheduleCronSpecBase.from_dict(dashboard_schedule_cron_spec_base_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


