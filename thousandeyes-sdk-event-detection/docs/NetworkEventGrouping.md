# NetworkEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_asn** | **int** | AS number of the source network (for network-pop and network events). | [optional] [readonly] 
**dest_asn** | **int** | AS number of the destination network (for network events). | [optional] [readonly] 
**source_country_code** | **str** | The source network&#39;s country code (for network-pop and network events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.network_event_grouping import NetworkEventGrouping

# Replace with a JSON object for NetworkEventGrouping that includes all required properties
json = "{}"
# create an instance of NetworkEventGrouping from a JSON string
network_event_grouping_instance = NetworkEventGrouping.from_json(json)
# print the JSON string representation of the object
print(network_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
network_event_grouping_dict = network_event_grouping_instance.to_dict()
# create an instance of NetworkEventGrouping from a dict
network_event_grouping_from_dict = NetworkEventGrouping.from_dict(network_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


