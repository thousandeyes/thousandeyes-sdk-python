# AsnDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**as_name** | **str** | Name of the provider. | [optional] [readonly] 
**as_number** | **int** | Unique number assigned to an organization (also referred to as service provider). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.asn_details import AsnDetails

# Replace with a JSON object for AsnDetails that includes all required properties
json = "{}"
# create an instance of AsnDetails from a JSON string
asn_details_instance = AsnDetails.from_json(json)
# print the JSON string representation of the object
print(asn_details_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
asn_details_dict = asn_details_instance.to_dict()
# create an instance of AsnDetails from a dict
asn_details_from_dict = AsnDetails.from_dict(asn_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


