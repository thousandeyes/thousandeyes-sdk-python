# GatewayEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ip_address** | **str** | Gateway IP address (for gateway events). | [optional] [readonly] 
**mac_address** | **str** | Gateway MAC address (for gateway events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.gateway_event_grouping import GatewayEventGrouping

# Replace with a JSON object for GatewayEventGrouping that includes all required properties
json = "{}"
# create an instance of GatewayEventGrouping from a JSON string
gateway_event_grouping_instance = GatewayEventGrouping.from_json(json)
# print the JSON string representation of the object
print(gateway_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
gateway_event_grouping_dict = gateway_event_grouping_instance.to_dict()
# create an instance of GatewayEventGrouping from a dict
gateway_event_grouping_from_dict = GatewayEventGrouping.from_dict(gateway_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


