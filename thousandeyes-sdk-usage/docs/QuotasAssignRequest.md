# QuotasAssignRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organizations** | [**List[OrganizationQuota]**](OrganizationQuota.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.quotas_assign_request import QuotasAssignRequest

# Replace with a JSON object for QuotasAssignRequest that includes all required properties
json = "{}"
# create an instance of QuotasAssignRequest from a JSON string
quotas_assign_request_instance = QuotasAssignRequest.from_json(json)
# print the JSON string representation of the object
print(quotas_assign_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
quotas_assign_request_dict = quotas_assign_request_instance.to_dict()
# create an instance of QuotasAssignRequest from a dict
quotas_assign_request_from_dict = QuotasAssignRequest.from_dict(quotas_assign_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


