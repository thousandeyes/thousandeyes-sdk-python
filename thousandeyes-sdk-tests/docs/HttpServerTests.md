# HttpServerTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedHttpServerTest]**](UnexpandedHttpServerTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.http_server_tests import HttpServerTests

# Replace with a JSON object for HttpServerTests that includes all required properties
json = "{}"
# create an instance of HttpServerTests from a JSON string
http_server_tests_instance = HttpServerTests.from_json(json)
# print the JSON string representation of the object
print(http_server_tests_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
http_server_tests_dict = http_server_tests_instance.to_dict()
# create an instance of HttpServerTests from a dict
http_server_tests_from_dict = HttpServerTests.from_dict(http_server_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


