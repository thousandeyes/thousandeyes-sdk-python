# DashboardGlobalFilterId


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**global_filter_id** | **str** | Default global dashboard filter ID (obtained from &#x60;/dashboards/filters&#x60; endpoint). | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.dashboard_global_filter_id import DashboardGlobalFilterId

# Replace with a JSON object for DashboardGlobalFilterId that includes all required properties
json = "{}"
# create an instance of DashboardGlobalFilterId from a JSON string
dashboard_global_filter_id_instance = DashboardGlobalFilterId.from_json(json)
# print the JSON string representation of the object
print(dashboard_global_filter_id_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dashboard_global_filter_id_dict = dashboard_global_filter_id_instance.to_dict()
# create an instance of DashboardGlobalFilterId from a dict
dashboard_global_filter_id_from_dict = DashboardGlobalFilterId.from_dict(dashboard_global_filter_id_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


