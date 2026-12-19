# ApiReportSnapshotTimeSpan

Time span of the dashboard snapshot.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_date** | **str** | UTC start date of dashboard snapshot. | [optional] 
**start** | **datetime** | UTC start date of dashboard snapshot (ISO date-time format). | [optional] 
**duration** | **int** | Duration of dashboard snapshot in seconds. | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_report_snapshot_time_span import ApiReportSnapshotTimeSpan

# Replace with a JSON object for ApiReportSnapshotTimeSpan that includes all required properties
json = "{}"
# create an instance of ApiReportSnapshotTimeSpan from a JSON string
api_report_snapshot_time_span_instance = ApiReportSnapshotTimeSpan.from_json(json)
# print the JSON string representation of the object
print(api_report_snapshot_time_span_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_report_snapshot_time_span_dict = api_report_snapshot_time_span_instance.to_dict()
# create an instance of ApiReportSnapshotTimeSpan from a dict
api_report_snapshot_time_span_from_dict = ApiReportSnapshotTimeSpan.from_dict(api_report_snapshot_time_span_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


