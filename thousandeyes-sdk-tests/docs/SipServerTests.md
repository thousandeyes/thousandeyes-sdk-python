# SipServerTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedSipServerTest]**](UnexpandedSipServerTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.sip_server_tests import SipServerTests

# Replace with a JSON object for SipServerTests that includes all required properties
json = "{}"
# create an instance of SipServerTests from a JSON string
sip_server_tests_instance = SipServerTests.from_json(json)
# print the JSON string representation of the object
print(sip_server_tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
sip_server_tests_dict = sip_server_tests_instance.to_dict()
# create an instance of SipServerTests from a dict
sip_server_tests_from_dict = SipServerTests.from_dict(sip_server_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


