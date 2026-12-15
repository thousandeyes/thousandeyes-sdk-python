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

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
dashboard_snapshot_response_dict = dashboard_snapshot_response_instance.to_dict()
# create an instance of DashboardSnapshotResponse from a dict
dashboard_snapshot_response_from_dict = DashboardSnapshotResponse.from_dict(dashboard_snapshot_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


