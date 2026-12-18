# FtpServerTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedFtpServerTest]**](UnexpandedFtpServerTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.ftp_server_tests import FtpServerTests

# Replace with a JSON object for FtpServerTests that includes all required properties
json = "{}"
# create an instance of FtpServerTests from a JSON string
ftp_server_tests_instance = FtpServerTests.from_json(json)
# print the JSON string representation of the object
print(ftp_server_tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
ftp_server_tests_dict = ftp_server_tests_instance.to_dict()
# create an instance of FtpServerTests from a dict
ftp_server_tests_from_dict = FtpServerTests.from_dict(ftp_server_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


