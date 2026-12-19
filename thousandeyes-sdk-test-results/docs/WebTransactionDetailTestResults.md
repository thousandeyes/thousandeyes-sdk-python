# WebTransactionDetailTestResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[WebTransactionDetailTestResult]**](WebTransactionDetailTestResult.md) |  | [optional] 
**test** | [**SimpleTest**](SimpleTest.md) |  | [optional] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.web_transaction_detail_test_results import WebTransactionDetailTestResults

# Replace with a JSON object for WebTransactionDetailTestResults that includes all required properties
json = "{}"
# create an instance of WebTransactionDetailTestResults from a JSON string
web_transaction_detail_test_results_instance = WebTransactionDetailTestResults.from_json(json)
# print the JSON string representation of the object
print(web_transaction_detail_test_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
web_transaction_detail_test_results_dict = web_transaction_detail_test_results_instance.to_dict()
# create an instance of WebTransactionDetailTestResults from a dict
web_transaction_detail_test_results_from_dict = WebTransactionDetailTestResults.from_dict(web_transaction_detail_test_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


