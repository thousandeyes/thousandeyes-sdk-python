# DnsServerTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedDnsServerTest]**](UnexpandedDnsServerTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.dns_server_tests import DnsServerTests

# Replace with a JSON object for DnsServerTests that includes all required properties
json = "{}"
# create an instance of DnsServerTests from a JSON string
dns_server_tests_instance = DnsServerTests.from_json(json)
# print the JSON string representation of the object
print(dns_server_tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dns_server_tests_dict = dns_server_tests_instance.to_dict()
# create an instance of DnsServerTests from a dict
dns_server_tests_from_dict = DnsServerTests.from_dict(dns_server_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


