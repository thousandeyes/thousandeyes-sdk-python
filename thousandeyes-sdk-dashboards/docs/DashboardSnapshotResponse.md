# DashboardSnapshotResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**snapshot_id** | **str** | Identifier of the dashboard snapshot. | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_snapshot_response import DashboardSnapshotResponse

# Replace with a JSON object for DashboardSnapshotResponse that includes all required properties
json = "{}"
# create an instance of DashboardSnapshotResponse from a JSON string
dashboard_snapshot_response_instance = DashboardSnapshotResponse.from_json(json)
# print the JSON string representation of the object
print(dashboard_snapshot_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_snapshot_response_dict = dashboard_snapshot_response_instance.to_dict()
# create an instance of DashboardSnapshotResponse from a dict
dashboard_snapshot_response_from_dict = DashboardSnapshotResponse.from_dict(dashboard_snapshot_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


