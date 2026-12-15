# EndpointNetworkTestUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval** | [**TestInterval**](TestInterval.md) |  | [optional] 
**test_name** | **str** | Name of the test. | [optional] 
**protocol** | [**EndpointTestProtocol**](EndpointTestProtocol.md) |  | [optional] 
**is_enabled** | **bool** | Indicates if test is enabled. | [optional] [default to True]
**tcp_probe_mode** | [**TestProbeMode**](TestProbeMode.md) |  | [optional] 
**agent_selector_type** | [**EndpointTestPatchAgentSelectorType**](EndpointTestPatchAgentSelectorType.md) |  | [optional] 
**agents** | **List[str]** | Replacement agent UUIDs. Only valid for specific-agents. | [optional] 
**tag_ids** | **List[str]** | Replacement tag IDs, resolved in the caller&#39;s account group. Only valid for agent-tags, or an existing tag selector when the type is omitted. | [optional] 
**max_machines** | **int** | Maximum number of agents executing the test, subject to the account&#39;s scheduled or dynamic test limit. | [optional] 
**port** | **int** | Target port. | [optional] [default to 49153]
**server** | **str** | Target domain name or IP address. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_tests.models.endpoint_network_test_update import EndpointNetworkTestUpdate

# Replace with a JSON object for EndpointNetworkTestUpdate that includes all required properties
json = "{}"
# create an instance of EndpointNetworkTestUpdate from a JSON string
endpoint_network_test_update_instance = EndpointNetworkTestUpdate.from_json(json)
# print the JSON string representation of the object
print(endpoint_network_test_update_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_network_test_update_dict = endpoint_network_test_update_instance.to_dict()
# create an instance of EndpointNetworkTestUpdate from a dict
endpoint_network_test_update_from_dict = EndpointNetworkTestUpdate.from_dict(endpoint_network_test_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


