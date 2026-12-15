# TestDnsServer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**server_id** | **str** | Unique identifier of the DNS server. | [optional] 
**server_name** | **str** | Fully qualified domain name (FQDN) of DNS server. | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.test_dns_server import TestDnsServer

# Replace with a JSON object for TestDnsServer that includes all required properties
json = "{}"
# create an instance of TestDnsServer from a JSON string
test_dns_server_instance = TestDnsServer.from_json(json)
# print the JSON string representation of the object
print(test_dns_server_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
test_dns_server_dict = test_dns_server_instance.to_dict()
# create an instance of TestDnsServer from a dict
test_dns_server_from_dict = TestDnsServer.from_dict(test_dns_server_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


