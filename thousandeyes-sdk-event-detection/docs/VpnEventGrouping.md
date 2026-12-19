# VpnEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**vpn_type** | **str** | VPN type (for vpn events). | [optional] [readonly] 
**vpn_server_ip_address** | **str** | VPN server IP address (for vpn events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.vpn_event_grouping import VpnEventGrouping

# Replace with a JSON object for VpnEventGrouping that includes all required properties
json = "{}"
# create an instance of VpnEventGrouping from a JSON string
vpn_event_grouping_instance = VpnEventGrouping.from_json(json)
# print the JSON string representation of the object
print(vpn_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
vpn_event_grouping_dict = vpn_event_grouping_instance.to_dict()
# create an instance of VpnEventGrouping from a dict
vpn_event_grouping_from_dict = VpnEventGrouping.from_dict(vpn_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


