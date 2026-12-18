# AccountGroupRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_group_name** | **str** | The name of the account group | 
**agents** | **List[str]** | To grant access to enterprise agents, specify the agent list. Note that this is not an additive list - the full list must be specified if changing access to agents. | [optional] 

## Example

```python
from thousandeyes_sdk.administrative.models.account_group_request import AccountGroupRequest

# Replace with a JSON object for AccountGroupRequest that includes all required properties
json = "{}"
# create an instance of AccountGroupRequest from a JSON string
account_group_request_instance = AccountGroupRequest.from_json(json)
# print the JSON string representation of the object
print(account_group_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
account_group_request_dict = account_group_request_instance.to_dict()
# create an instance of AccountGroupRequest from a dict
account_group_request_from_dict = AccountGroupRequest.from_dict(account_group_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


