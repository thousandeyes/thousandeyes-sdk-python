# EndpointTestBulkDeleteResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deleted_test_ids** | **List[str]** | IDs of tests deleted by this request. Empty when no tests were deleted. | 

## Example

```python
from thousandeyes_sdk.endpoint_tests.models.endpoint_test_bulk_delete_result import EndpointTestBulkDeleteResult

# Replace with a JSON object for EndpointTestBulkDeleteResult that includes all required properties
json = "{}"
# create an instance of EndpointTestBulkDeleteResult from a JSON string
endpoint_test_bulk_delete_result_instance = EndpointTestBulkDeleteResult.from_json(json)
# print the JSON string representation of the object
print(endpoint_test_bulk_delete_result_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_test_bulk_delete_result_dict = endpoint_test_bulk_delete_result_instance.to_dict()
# create an instance of EndpointTestBulkDeleteResult from a dict
endpoint_test_bulk_delete_result_from_dict = EndpointTestBulkDeleteResult.from_dict(endpoint_test_bulk_delete_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


