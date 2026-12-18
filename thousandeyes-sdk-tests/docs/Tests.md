# Tests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[SimpleTest]**](SimpleTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.tests import Tests

# Replace with a JSON object for Tests that includes all required properties
json = "{}"
# create an instance of Tests from a JSON string
tests_instance = Tests.from_json(json)
# print the JSON string representation of the object
print(tests_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
tests_dict = tests_instance.to_dict()
# create an instance of Tests from a dict
tests_from_dict = Tests.from_dict(tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


