# DashboardLinks

A links object containing the self and the snapshots links.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_self** | [**Link**](Link.md) |  | [optional] 
**snapshots** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_links import DashboardLinks

# Replace with a JSON object for DashboardLinks that includes all required properties
json = "{}"
# create an instance of DashboardLinks from a JSON string
dashboard_links_instance = DashboardLinks.from_json(json)
# print the JSON string representation of the object
print(dashboard_links_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_links_dict = dashboard_links_instance.to_dict()
# create an instance of DashboardLinks from a dict
dashboard_links_from_dict = DashboardLinks.from_dict(dashboard_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


