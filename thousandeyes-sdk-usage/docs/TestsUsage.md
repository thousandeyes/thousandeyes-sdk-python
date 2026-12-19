# TestsUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**breakdowns** | [**List[UnitsByTests]**](UnitsByTests.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.tests_usage import TestsUsage

# Replace with a JSON object for TestsUsage that includes all required properties
json = "{}"
# create an instance of TestsUsage from a JSON string
tests_usage_instance = TestsUsage.from_json(json)
# print the JSON string representation of the object
print(tests_usage_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
tests_usage_dict = tests_usage_instance.to_dict()
# create an instance of TestsUsage from a dict
tests_usage_from_dict = TestsUsage.from_dict(tests_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


