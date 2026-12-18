# AccountGroupRole


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_group** | [**AccountGroup**](AccountGroup.md) |  | [optional] 
**roles** | [**List[Role]**](Role.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.administrative.models.account_group_role import AccountGroupRole

# Replace with a JSON object for AccountGroupRole that includes all required properties
json = "{}"
# create an instance of AccountGroupRole from a JSON string
account_group_role_instance = AccountGroupRole.from_json(json)
# print the JSON string representation of the object
print(account_group_role_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
account_group_role_dict = account_group_role_instance.to_dict()
# create an instance of AccountGroupRole from a dict
account_group_role_from_dict = AccountGroupRole.from_dict(account_group_role_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


