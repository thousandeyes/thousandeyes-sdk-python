# BaseRole


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Name of the role. | [optional] 
**role_id** | **str** | Unique ID representing the role. | [optional] 
**is_builtin** | **bool** | Flag indicating if the role is built-in (Account Admin, Organization Admin, Regular User). | [optional] 

## Example

```python
from thousandeyes_sdk.administrative.models.base_role import BaseRole

# Replace with a JSON object for BaseRole that includes all required properties
json = "{}"
# create an instance of BaseRole from a JSON string
base_role_instance = BaseRole.from_json(json)
# print the JSON string representation of the object
print(base_role_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
base_role_dict = base_role_instance.to_dict()
# create an instance of BaseRole from a dict
base_role_from_dict = BaseRole.from_dict(base_role_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


