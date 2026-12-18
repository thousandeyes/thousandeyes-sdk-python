# TestResultAppLinks


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_link** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.test_result_app_links import TestResultAppLinks

# Replace with a JSON object for TestResultAppLinks that includes all required properties
json = "{}"
# create an instance of TestResultAppLinks from a JSON string
test_result_app_links_instance = TestResultAppLinks.from_json(json)
# print the JSON string representation of the object
print(test_result_app_links_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
test_result_app_links_dict = test_result_app_links_instance.to_dict()
# create an instance of TestResultAppLinks from a dict
test_result_app_links_from_dict = TestResultAppLinks.from_dict(test_result_app_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


