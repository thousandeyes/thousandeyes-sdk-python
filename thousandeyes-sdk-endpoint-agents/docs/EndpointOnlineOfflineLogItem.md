# EndpointOnlineOfflineLogItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**log_item_type** | [**EndpointOnlineOfflineLogItemType**](EndpointOnlineOfflineLogItemType.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_online_offline_log_item import EndpointOnlineOfflineLogItem

# Replace with a JSON object for EndpointOnlineOfflineLogItem that includes all required properties
json = "{}"
# create an instance of EndpointOnlineOfflineLogItem from a JSON string
endpoint_online_offline_log_item_instance = EndpointOnlineOfflineLogItem.from_json(json)
# print the JSON string representation of the object
print(endpoint_online_offline_log_item_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_online_offline_log_item_dict = endpoint_online_offline_log_item_instance.to_dict()
# create an instance of EndpointOnlineOfflineLogItem from a dict
endpoint_online_offline_log_item_from_dict = EndpointOnlineOfflineLogItem.from_dict(endpoint_online_offline_log_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


