# WirelessEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ssid** | **str** | Wireless network SSID (for wireless events). | [optional] [readonly] 
**bssid** | **str** | Wireless network BSSID (for wireless events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.wireless_event_grouping import WirelessEventGrouping

# Replace with a JSON object for WirelessEventGrouping that includes all required properties
json = "{}"
# create an instance of WirelessEventGrouping from a JSON string
wireless_event_grouping_instance = WirelessEventGrouping.from_json(json)
# print the JSON string representation of the object
print(wireless_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
wireless_event_grouping_dict = wireless_event_grouping_instance.to_dict()
# create an instance of WirelessEventGrouping from a dict
wireless_event_grouping_from_dict = WirelessEventGrouping.from_dict(wireless_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


