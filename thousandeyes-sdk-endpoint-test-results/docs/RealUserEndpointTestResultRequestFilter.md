# RealUserEndpointTestResultRequestFilter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **List[str]** | Location of the endpoint agent. | [optional] 
**connection** | [**List[InterfaceHardwareType]**](InterfaceHardwareType.md) |  | [optional] 
**platform** | [**List[Platform]**](Platform.md) |  | [optional] 
**gateway** | **List[str]** | Endpoint agent default gateway IP address. | [optional] 
**proxy_target** | **List[str]** | Endpoint agent proxy IP address. | [optional] 
**vpn_target** | **List[str]** | Endpoint agent VPN endpoint IP address. | [optional] 
**agent_id** | **List[str]** | Endpoint agent ID. | [optional] 
**network_id** | **List[str]** | Network ID. | [optional] 
**ssid** | **List[str]** | WiFi SSID. | [optional] 
**bssid** | **List[str]** | WiFi BSSID. | [optional] 
**nic_model** | **List[str]** | Filters results to NIC models that exactly match one of the provided values. Matching is case-sensitive. | [optional] 
**nic_driver_version** | **List[str]** | Filters results to NIC driver versions that exactly match one of the provided values. Matching is case-sensitive. | [optional] 
**destination_ip** | **List[str]** | Web site destination IP address. | [optional] 
**domain** | **List[str]** | Web site base domain visited during the session. | [optional] 
**trigger** | [**List[Trigger]**](Trigger.md) | Real user test trigger. | [optional] 
**visited_site** | **List[str]** | Web site domain visited during the session. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.real_user_endpoint_test_result_request_filter import RealUserEndpointTestResultRequestFilter

# Replace with a JSON object for RealUserEndpointTestResultRequestFilter that includes all required properties
json = "{}"
# create an instance of RealUserEndpointTestResultRequestFilter from a JSON string
real_user_endpoint_test_result_request_filter_instance = RealUserEndpointTestResultRequestFilter.from_json(json)
# print the JSON string representation of the object
print(real_user_endpoint_test_result_request_filter_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
real_user_endpoint_test_result_request_filter_dict = real_user_endpoint_test_result_request_filter_instance.to_dict()
# create an instance of RealUserEndpointTestResultRequestFilter from a dict
real_user_endpoint_test_result_request_filter_from_dict = RealUserEndpointTestResultRequestFilter.from_dict(real_user_endpoint_test_result_request_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


