# PageLoadTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tests** | [**List[UnexpandedPageLoadTest]**](UnexpandedPageLoadTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.page_load_tests import PageLoadTests

# Replace with a JSON object for PageLoadTests that includes all required properties
json = "{}"
# create an instance of PageLoadTests from a JSON string
page_load_tests_instance = PageLoadTests.from_json(json)
# print the JSON string representation of the object
print(page_load_tests_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
page_load_tests_dict = page_load_tests_instance.to_dict()
# create an instance of PageLoadTests from a dict
page_load_tests_from_dict = PageLoadTests.from_dict(page_load_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


