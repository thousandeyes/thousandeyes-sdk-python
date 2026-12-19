# BgpUpdates


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**updates** | [**List[BgpUpdate]**](BgpUpdate.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.bgp_updates.models.bgp_updates import BgpUpdates

# Replace with a JSON object for BgpUpdates that includes all required properties
json = "{}"
# create an instance of BgpUpdates from a JSON string
bgp_updates_instance = BgpUpdates.from_json(json)
# print the JSON string representation of the object
print(bgp_updates_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
bgp_updates_dict = bgp_updates_instance.to_dict()
# create an instance of BgpUpdates from a dict
bgp_updates_from_dict = BgpUpdates.from_dict(bgp_updates_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


