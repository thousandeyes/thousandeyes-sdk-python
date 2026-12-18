# TargetNetworkEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prefix** | **str** | Prefix value for target-network events. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.target_network_event_grouping import TargetNetworkEventGrouping

# Replace with a JSON object for TargetNetworkEventGrouping that includes all required properties
json = "{}"
# create an instance of TargetNetworkEventGrouping from a JSON string
target_network_event_grouping_instance = TargetNetworkEventGrouping.from_json(json)
# print the JSON string representation of the object
print(target_network_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
target_network_event_grouping_dict = target_network_event_grouping_instance.to_dict()
# create an instance of TargetNetworkEventGrouping from a dict
target_network_event_grouping_from_dict = TargetNetworkEventGrouping.from_dict(target_network_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


