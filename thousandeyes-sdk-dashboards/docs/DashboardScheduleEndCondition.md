# DashboardScheduleEndCondition

Condition that determines when the recurring schedule ends.

## Composed model

`DashboardScheduleEndCondition` is one of the following types. The value is stored in its `actual_instance` attribute.

- [DashboardScheduleNeverEndCondition](DashboardScheduleNeverEndCondition.md)
- [DashboardScheduleAfterEndCondition](DashboardScheduleAfterEndCondition.md)
- [DashboardScheduleDateEndCondition](DashboardScheduleDateEndCondition.md)

The `endConditionType` property determines which type is used.

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_schedule_end_condition import DashboardScheduleEndCondition
from thousandeyes_sdk.dashboards.models.dashboard_schedule_never_end_condition import DashboardScheduleNeverEndCondition

# Replace with a JSON object for DashboardScheduleEndCondition that includes all required properties
json = "{}"
# create an instance of DashboardScheduleEndCondition from a JSON string
dashboard_schedule_end_condition_instance = DashboardScheduleEndCondition.from_json(json)
# print the JSON string representation of the object
print(dashboard_schedule_end_condition_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(dashboard_schedule_end_condition_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(dashboard_schedule_end_condition_instance.actual_instance, DashboardScheduleNeverEndCondition):
    print(dashboard_schedule_end_condition_instance.actual_instance.end_condition_type)
# wrap an instance of one of the types listed above
dashboard_schedule_end_condition_wrapped = DashboardScheduleEndCondition(actual_instance=dashboard_schedule_end_condition_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_schedule_end_condition_dict = dashboard_schedule_end_condition_instance.to_dict()
# create an instance of DashboardScheduleEndCondition from a dict
dashboard_schedule_end_condition_from_dict = DashboardScheduleEndCondition.from_dict(dashboard_schedule_end_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


