# DashboardScheduleCronSpec

Cron-style recurrence specification for a dashboard snapshot schedule.

## Composed model

`DashboardScheduleCronSpec` is one of the following types. The value is stored in its `actual_instance` attribute.

- [DashboardScheduleNonCustomCronSpec](DashboardScheduleNonCustomCronSpec.md)
- [DashboardScheduleCustomCronSpec](DashboardScheduleCustomCronSpec.md)

The `repeat` property determines which type is used.

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_cron_spec import DashboardScheduleCronSpec
from thousandeyes_sdk.dashboards.models.dashboard_schedule_non_custom_cron_spec import DashboardScheduleNonCustomCronSpec

# Replace with a JSON object for DashboardScheduleCronSpec that includes all required properties
json = "{}"
# create an instance of DashboardScheduleCronSpec from a JSON string
dashboard_schedule_cron_spec_instance = DashboardScheduleCronSpec.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_cron_spec_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(dashboard_schedule_cron_spec_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(dashboard_schedule_cron_spec_instance.actual_instance, DashboardScheduleNonCustomCronSpec):
    print(dashboard_schedule_cron_spec_instance.actual_instance.start_time)
# wrap an instance of one of the types listed above
dashboard_schedule_cron_spec_wrapped = DashboardScheduleCronSpec(actual_instance=dashboard_schedule_cron_spec_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_schedule_cron_spec_dict = dashboard_schedule_cron_spec_instance.to_dict()
# create an instance of DashboardScheduleCronSpec from a dict
dashboard_schedule_cron_spec_from_dict = DashboardScheduleCronSpec.from_dict(dashboard_schedule_cron_spec_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


