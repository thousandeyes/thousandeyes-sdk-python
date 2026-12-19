# ProxyEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**proxy** | **str** | Proxy name or IP (for proxy events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.proxy_event_grouping import ProxyEventGrouping

# Replace with a JSON object for ProxyEventGrouping that includes all required properties
json = "{}"
# create an instance of ProxyEventGrouping from a JSON string
proxy_event_grouping_instance = ProxyEventGrouping.from_json(json)
# print the JSON string representation of the object
print(proxy_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
proxy_event_grouping_dict = proxy_event_grouping_instance.to_dict()
# create an instance of ProxyEventGrouping from a dict
proxy_event_grouping_from_dict = ProxyEventGrouping.from_dict(proxy_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


