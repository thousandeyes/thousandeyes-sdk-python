# AffectedTests


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** | The total number affected. | [optional] [readonly] 
**in_account_group** | **int** | Indicates if in the affected account group. | [optional] [readonly] 
**tests** | [**List[EventApiAffectedTest]**](EventApiAffectedTest.md) | List of affected tests. | [optional] 

## Example

```python
from thousandeyes_sdk.event_detection.models.affected_tests import AffectedTests

# Replace with a JSON object for AffectedTests that includes all required properties
json = "{}"
# create an instance of AffectedTests from a JSON string
affected_tests_instance = AffectedTests.from_json(json)
# print the JSON string representation of the object
print(affected_tests_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
affected_tests_dict = affected_tests_instance.to_dict()
# create an instance of AffectedTests from a dict
affected_tests_from_dict = AffectedTests.from_dict(affected_tests_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


