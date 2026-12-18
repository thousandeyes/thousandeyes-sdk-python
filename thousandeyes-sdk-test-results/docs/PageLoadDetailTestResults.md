# PageLoadDetailTestResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[PageLoadDetailTestResult]**](PageLoadDetailTestResult.md) |  | [optional] 
**test** | [**SimpleTest**](SimpleTest.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.page_load_detail_test_results import PageLoadDetailTestResults

# Replace with a JSON object for PageLoadDetailTestResults that includes all required properties
json = "{}"
# create an instance of PageLoadDetailTestResults from a JSON string
page_load_detail_test_results_instance = PageLoadDetailTestResults.from_json(json)
# print the JSON string representation of the object
print(page_load_detail_test_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
page_load_detail_test_results_dict = page_load_detail_test_results_instance.to_dict()
# create an instance of PageLoadDetailTestResults from a dict
page_load_detail_test_results_from_dict = PageLoadDetailTestResults.from_dict(page_load_detail_test_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


