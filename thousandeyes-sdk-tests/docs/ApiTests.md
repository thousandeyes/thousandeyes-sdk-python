# ApiTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedApiTest]**](UnexpandedApiTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.api_tests import ApiTests

# Replace with a JSON object for ApiTests that includes all required properties
json = "{}"
# create an instance of ApiTests from a JSON string
api_tests_instance = ApiTests.from_json(json)
# print the JSON string representation of the object
print(api_tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_tests_dict = api_tests_instance.to_dict()
# create an instance of ApiTests from a dict
api_tests_from_dict = ApiTests.from_dict(api_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


