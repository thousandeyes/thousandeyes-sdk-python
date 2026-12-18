# TestVersionHistoryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 
**test_version_history** | [**List[TestVersionHistory]**](TestVersionHistory.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.test_version_history_response import TestVersionHistoryResponse

# Replace with a JSON object for TestVersionHistoryResponse that includes all required properties
json = "{}"
# create an instance of TestVersionHistoryResponse from a JSON string
test_version_history_response_instance = TestVersionHistoryResponse.from_json(json)
# print the JSON string representation of the object
print(test_version_history_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
test_version_history_response_dict = test_version_history_response_instance.to_dict()
# create an instance of TestVersionHistoryResponse from a dict
test_version_history_response_from_dict = TestVersionHistoryResponse.from_dict(test_version_history_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


