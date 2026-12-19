# BgpTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedBgpTest]**](UnexpandedBgpTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.bgp_tests import BgpTests

# Replace with a JSON object for BgpTests that includes all required properties
json = "{}"
# create an instance of BgpTests from a JSON string
bgp_tests_instance = BgpTests.from_json(json)
# print the JSON string representation of the object
print(bgp_tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
bgp_tests_dict = bgp_tests_instance.to_dict()
# create an instance of BgpTests from a dict
bgp_tests_from_dict = BgpTests.from_dict(bgp_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


