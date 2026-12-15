# AccountGroupQuota


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **int** | Value of the quota for the given Account Group. | [optional] 
**aid** | **str** | Unique ID of the account group. | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.account_group_quota import AccountGroupQuota

# Replace with a JSON object for AccountGroupQuota that includes all required properties
json = "{}"
# create an instance of AccountGroupQuota from a JSON string
account_group_quota_instance = AccountGroupQuota.from_json(json)
# print the JSON string representation of the object
print(account_group_quota_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
account_group_quota_dict = account_group_quota_instance.to_dict()
# create an instance of AccountGroupQuota from a dict
account_group_quota_from_dict = AccountGroupQuota.from_dict(account_group_quota_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


