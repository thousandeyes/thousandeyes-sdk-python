# NameServerEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**server_name** | **str** | Name server hostname (for name-server events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.name_server_event_grouping import NameServerEventGrouping

# Replace with a JSON object for NameServerEventGrouping that includes all required properties
json = "{}"
# create an instance of NameServerEventGrouping from a JSON string
name_server_event_grouping_instance = NameServerEventGrouping.from_json(json)
# print the JSON string representation of the object
print(name_server_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
name_server_event_grouping_dict = name_server_event_grouping_instance.to_dict()
# create an instance of NameServerEventGrouping from a dict
name_server_event_grouping_from_dict = NameServerEventGrouping.from_dict(name_server_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


