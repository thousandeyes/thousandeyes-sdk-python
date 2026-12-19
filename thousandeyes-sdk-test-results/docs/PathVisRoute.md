# PathVisRoute


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path_id** | **str** | Unique ID of path trace | [optional] [readonly] 
**hops** | [**List[PathVisHop]**](PathVisHop.md) | Array of hop objects indicating each step in the traceroute | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.path_vis_route import PathVisRoute

# Replace with a JSON object for PathVisRoute that includes all required properties
json = "{}"
# create an instance of PathVisRoute from a JSON string
path_vis_route_instance = PathVisRoute.from_json(json)
# print the JSON string representation of the object
print(path_vis_route_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
path_vis_route_dict = path_vis_route_instance.to_dict()
# create an instance of PathVisRoute from a dict
path_vis_route_from_dict = PathVisRoute.from_dict(path_vis_route_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


