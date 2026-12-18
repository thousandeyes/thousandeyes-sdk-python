# Permission


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | Label corresponding to the permission. | [optional] 
**permission_id** | **str** | Unique ID representing the permission. | [optional] 
**is_management_permission** | **bool** | Flag indicating whether the permission is classified as a management permission. | [optional] 
**permission** | **str** | Permission name | [optional] 

## Example

```python
from thousandeyes_sdk.administrative.models.permission import Permission

# Replace with a JSON object for Permission that includes all required properties
json = "{}"
# create an instance of Permission from a JSON string
permission_instance = Permission.from_json(json)
# print the JSON string representation of the object
print(permission_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
permission_dict = permission_instance.to_dict()
# create an instance of Permission from a dict
permission_from_dict = Permission.from_dict(permission_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


