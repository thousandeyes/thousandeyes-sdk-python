# EndpointTestsDataThresholdFilters

All filters are applied based on the conditional operator (and/or).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filters** | [**List[EndpointTestsDataThresholdFilter]**](EndpointTestsDataThresholdFilter.md) |  | [optional] 
**conditional_operator** | [**ConditionalOperator**](ConditionalOperator.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_tests_data_threshold_filters import EndpointTestsDataThresholdFilters

# Replace with a JSON object for EndpointTestsDataThresholdFilters that includes all required properties
json = "{}"
# create an instance of EndpointTestsDataThresholdFilters from a JSON string
endpoint_tests_data_threshold_filters_instance = EndpointTestsDataThresholdFilters.from_json(json)
# print the JSON string representation of the object
print(endpoint_tests_data_threshold_filters_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_tests_data_threshold_filters_dict = endpoint_tests_data_threshold_filters_instance.to_dict()
# create an instance of EndpointTestsDataThresholdFilters from a dict
endpoint_tests_data_threshold_filters_from_dict = EndpointTestsDataThresholdFilters.from_dict(endpoint_tests_data_threshold_filters_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


