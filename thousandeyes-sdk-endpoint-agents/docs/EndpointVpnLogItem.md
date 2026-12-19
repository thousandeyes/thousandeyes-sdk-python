# EndpointVpnLogItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**log_item_type** | [**EndpointVpnLogItemType**](EndpointVpnLogItemType.md) |  | [optional] 
**vpn_type** | [**EndpointVpnType**](EndpointVpnType.md) |  | [optional] 
**vpn_server_name** | **str** | VPN server name. | [optional] [readonly] 
**vpn_server_address** | **str** | VPN server address. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_vpn_log_item import EndpointVpnLogItem

# Replace with a JSON object for EndpointVpnLogItem that includes all required properties
json = "{}"
# create an instance of EndpointVpnLogItem from a JSON string
endpoint_vpn_log_item_instance = EndpointVpnLogItem.from_json(json)
# print the JSON string representation of the object
print(endpoint_vpn_log_item_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_vpn_log_item_dict = endpoint_vpn_log_item_instance.to_dict()
# create an instance of EndpointVpnLogItem from a dict
endpoint_vpn_log_item_from_dict = EndpointVpnLogItem.from_dict(endpoint_vpn_log_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


