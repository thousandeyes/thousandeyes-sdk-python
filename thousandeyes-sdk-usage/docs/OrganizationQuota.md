# OrganizationQuota


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **int** | Value of the quota for the given Organization. | 
**org_id** | **str** | Unique ID of the organization. | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.organization_quota import OrganizationQuota

# Replace with a JSON object for OrganizationQuota that includes all required properties
json = "{}"
# create an instance of OrganizationQuota from a JSON string
organization_quota_instance = OrganizationQuota.from_json(json)
# print the JSON string representation of the object
print(organization_quota_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
organization_quota_dict = organization_quota_instance.to_dict()
# create an instance of OrganizationQuota from a dict
organization_quota_from_dict = OrganizationQuota.from_dict(organization_quota_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


