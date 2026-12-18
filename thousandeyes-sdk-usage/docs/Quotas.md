# Quotas


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**quotas** | [**List[Quota]**](Quota.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.quotas import Quotas

# Replace with a JSON object for Quotas that includes all required properties
json = "{}"
# create an instance of Quotas from a JSON string
quotas_instance = Quotas.from_json(json)
# print the JSON string representation of the object
print(quotas_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
quotas_dict = quotas_instance.to_dict()
# create an instance of Quotas from a dict
quotas_from_dict = Quotas.from_dict(quotas_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


