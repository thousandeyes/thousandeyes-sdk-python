# Quota


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_quota** | [**OrganizationQuota**](OrganizationQuota.md) |  | [optional] 
**account_group_quotas** | [**List[AccountGroupQuota]**](AccountGroupQuota.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.quota import Quota

# Replace with a JSON object for Quota that includes all required properties
json = "{}"
# create an instance of Quota from a JSON string
quota_instance = Quota.from_json(json)
# print the JSON string representation of the object
print(quota_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
quota_dict = quota_instance.to_dict()
# create an instance of Quota from a dict
quota_from_dict = Quota.from_dict(quota_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


