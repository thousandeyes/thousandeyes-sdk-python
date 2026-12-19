# HttpEndpointTestsDataSearchFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**test_id** | **List[str]** | Filter by test | [optional] 
**agent_id** | **List[str]** | Filter using the &#x60;agent-id&#x60;. | [optional] 
**user_principal_name** | **List[str]** | Filters results based on an array of &#x60;userPrincipalName&#x60; values. | [optional] 
**nic_model** | **List[str]** | Filters results to NIC models that exactly match one of the provided values. Matching is case-sensitive. | [optional] 
**nic_driver_version** | **List[str]** | Filters results to NIC driver versions that exactly match one of the provided values. Matching is case-sensitive. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.http_endpoint_tests_data_search_filter import HttpEndpointTestsDataSearchFilter

# Replace with a JSON object for HttpEndpointTestsDataSearchFilter that includes all required properties
json = "{}"
# create an instance of HttpEndpointTestsDataSearchFilter from a JSON string
http_endpoint_tests_data_search_filter_instance = HttpEndpointTestsDataSearchFilter.from_json(json)
# print the JSON string representation of the object
print(http_endpoint_tests_data_search_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
http_endpoint_tests_data_search_filter_dict = http_endpoint_tests_data_search_filter_instance.to_dict()
# create an instance of HttpEndpointTestsDataSearchFilter from a dict
http_endpoint_tests_data_search_filter_from_dict = HttpEndpointTestsDataSearchFilter.from_dict(http_endpoint_tests_data_search_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


