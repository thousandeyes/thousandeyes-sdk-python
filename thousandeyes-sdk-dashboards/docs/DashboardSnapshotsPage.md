# DashboardSnapshotsPage

Dashboard snapshots page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pages** | **Dict[str, object]** |  | [optional] 
**dashboard_snapshots** | [**List[ApiDashboardSnapshot]**](ApiDashboardSnapshot.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_snapshots_page import DashboardSnapshotsPage

# Replace with a JSON object for DashboardSnapshotsPage that includes all required properties
json = "{}"
# create an instance of DashboardSnapshotsPage from a JSON string
dashboard_snapshots_page_instance = DashboardSnapshotsPage.from_json(json)
# print the JSON string representation of the object
print(dashboard_snapshots_page_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
dashboard_snapshots_page_dict = dashboard_snapshots_page_instance.to_dict()
# create an instance of DashboardSnapshotsPage from a dict
dashboard_snapshots_page_from_dict = DashboardSnapshotsPage.from_dict(dashboard_snapshots_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


