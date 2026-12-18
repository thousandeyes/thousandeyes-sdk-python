# EndpointNetworkTopologyResultRequestFilter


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
**type** | [**List[NetworkTopologyType]**](NetworkTopologyType.md) | Web site base domain visited during the session. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_network_topology_result_request_filter import EndpointNetworkTopologyResultRequestFilter

# Replace with a JSON object for EndpointNetworkTopologyResultRequestFilter that includes all required properties
json = "{}"
# create an instance of EndpointNetworkTopologyResultRequestFilter from a JSON string
endpoint_network_topology_result_request_filter_instance = EndpointNetworkTopologyResultRequestFilter.from_json(json)
# print the JSON string representation of the object
print(endpoint_network_topology_result_request_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_network_topology_result_request_filter_dict = endpoint_network_topology_result_request_filter_instance.to_dict()
# create an instance of EndpointNetworkTopologyResultRequestFilter from a dict
endpoint_network_topology_result_request_filter_from_dict = EndpointNetworkTopologyResultRequestFilter.from_dict(endpoint_network_topology_result_request_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


