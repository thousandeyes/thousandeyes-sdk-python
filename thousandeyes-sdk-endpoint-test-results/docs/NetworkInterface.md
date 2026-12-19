# NetworkInterface


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ip_address** | **str** | Network IP address. | [optional] [readonly] 
**subnet_mask** | **str** | Network subnet mask - only for IPv4. | [optional] [readonly] 
**prefix_length** | **int** | Number of bits in the network prefix, for IPv4 and IPv6. | [optional] [readonly] 
**public_ip_address** | **str** | Network public IP address. | [optional] [readonly] 
**local_prefix** | **str** | Network local prefix. | [optional] [readonly] 
**public_ip_range** | **str** | Network public IP range. | [optional] [readonly] 
**dns_servers** | **List[str]** | Network DNS servers. | [optional] [readonly] 
**hardware_type** | [**InterfaceHardwareType**](InterfaceHardwareType.md) |  | [optional] 
**interface_name** | **str** | Network interface name. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.network_interface import NetworkInterface

# Replace with a JSON object for NetworkInterface that includes all required properties
json = "{}"
# create an instance of NetworkInterface from a JSON string
network_interface_instance = NetworkInterface.from_json(json)
# print the JSON string representation of the object
print(network_interface_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
network_interface_dict = network_interface_instance.to_dict()
# create an instance of NetworkInterface from a dict
network_interface_from_dict = NetworkInterface.from_dict(network_interface_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


