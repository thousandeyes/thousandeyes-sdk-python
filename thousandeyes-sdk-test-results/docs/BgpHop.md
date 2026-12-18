# BgpHop


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**asn** | **int** | ASN of transit autonomous system | [optional] [readonly] 
**as_name** | **str** | Name of autonomous system. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.test_results.models.bgp_hop import BgpHop

# Replace with a JSON object for BgpHop that includes all required properties
json = "{}"
# create an instance of BgpHop from a JSON string
bgp_hop_instance = BgpHop.from_json(json)
# print the JSON string representation of the object
print(bgp_hop_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
bgp_hop_dict = bgp_hop_instance.to_dict()
# create an instance of BgpHop from a dict
bgp_hop_from_dict = BgpHop.from_dict(bgp_hop_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


