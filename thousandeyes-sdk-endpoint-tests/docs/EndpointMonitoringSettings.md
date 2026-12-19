# EndpointMonitoringSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**monitoring_settings_id** | **str** | Unique ID of the monitoring settings. | [optional] [readonly] 
**monitoring_settings_type** | [**EndpointMonitoringSettingsType**](EndpointMonitoringSettingsType.md) |  | 
**agent_ids** | **List[str]** | Endpoint Agent IDs selected by the monitoring settings. | [optional] 
**tag_ids** | **List[str]** | Endpoint Agent tag IDs selected by the monitoring settings. | [optional] 
**label_ids** | **List[str]** | Legacy Endpoint Agent label IDs selected by the monitoring settings. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_tests.models.endpoint_monitoring_settings import EndpointMonitoringSettings

# Replace with a JSON object for EndpointMonitoringSettings that includes all required properties
json = "{}"
# create an instance of EndpointMonitoringSettings from a JSON string
endpoint_monitoring_settings_instance = EndpointMonitoringSettings.from_json(json)
# print the JSON string representation of the object
print(endpoint_monitoring_settings_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_monitoring_settings_dict = endpoint_monitoring_settings_instance.to_dict()
# create an instance of EndpointMonitoringSettings from a dict
endpoint_monitoring_settings_from_dict = EndpointMonitoringSettings.from_dict(endpoint_monitoring_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


