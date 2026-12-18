# TestSipCredentials


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**auth_user** | **str** | Username for authentication with SIP server. | [optional] 
**password** | **str** | Password for Basic/NTLM authentication. | [optional] 
**port** | **int** | Target port. | [default to 49153]
**protocol** | [**SipTestProtocol**](SipTestProtocol.md) |  | [optional] 
**sip_registrar** | **str** | SIP server to be tested, specified by domain name or IP address. | [optional] 
**user** | **str** | Username for SIP registration, should be unique within a ThousandEyes account group. | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.test_sip_credentials import TestSipCredentials

# Replace with a JSON object for TestSipCredentials that includes all required properties
json = "{}"
# create an instance of TestSipCredentials from a JSON string
test_sip_credentials_instance = TestSipCredentials.from_json(json)
# print the JSON string representation of the object
print(test_sip_credentials_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
test_sip_credentials_dict = test_sip_credentials_instance.to_dict()
# create an instance of TestSipCredentials from a dict
test_sip_credentials_from_dict = TestSipCredentials.from_dict(test_sip_credentials_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


