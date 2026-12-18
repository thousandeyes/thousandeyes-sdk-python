# DynamicEndpointTestsDataSearchFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **List[str]** | Filter using the &#x60;agent-id&#x60;. | [optional] 
**user_principal_name** | **List[str]** | Filters results based on an array of &#x60;userPrincipalName&#x60; values. | [optional] 
**nic_model** | **List[str]** | Filters results to NIC models that exactly match one of the provided values. Matching is case-sensitive. | [optional] 
**nic_driver_version** | **List[str]** | Filters results to NIC driver versions that exactly match one of the provided values. Matching is case-sensitive. | [optional] 
**webex_conference_id** | **List[str]** | Filter using the &#x60;conference-id&#x60; of the Webex call. | [optional] 
**webex_correlation_id** | **List[str]** | Filter using the &#x60;correlation-id&#x60; of the Webex call. | [optional] 
**webex_local_sip_session_id** | **List[str]** | Filter using the &#x60;local-sip-session-id&#x60; of the Webex call. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.dynamic_endpoint_tests_data_search_filter import DynamicEndpointTestsDataSearchFilter

# Replace with a JSON object for DynamicEndpointTestsDataSearchFilter that includes all required properties
json = "{}"
# create an instance of DynamicEndpointTestsDataSearchFilter from a JSON string
dynamic_endpoint_tests_data_search_filter_instance = DynamicEndpointTestsDataSearchFilter.from_json(json)
# print the JSON string representation of the object
print(dynamic_endpoint_tests_data_search_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dynamic_endpoint_tests_data_search_filter_dict = dynamic_endpoint_tests_data_search_filter_instance.to_dict()
# create an instance of DynamicEndpointTestsDataSearchFilter from a dict
dynamic_endpoint_tests_data_search_filter_from_dict = DynamicEndpointTestsDataSearchFilter.from_dict(dynamic_endpoint_tests_data_search_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


