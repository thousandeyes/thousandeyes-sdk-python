# EndpointAgentEthernetProfile

Information about the ethernet connectivity of this device. Only present if the hardware type is `ethernet`. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**link_speed** | **int** | Link speed in Mbps. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_ethernet_profile import EndpointAgentEthernetProfile

# Replace with a JSON object for EndpointAgentEthernetProfile that includes all required properties
json = "{}"
# create an instance of EndpointAgentEthernetProfile from a JSON string
endpoint_agent_ethernet_profile_instance = EndpointAgentEthernetProfile.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_ethernet_profile_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_agent_ethernet_profile_dict = endpoint_agent_ethernet_profile_instance.to_dict()
# create an instance of EndpointAgentEthernetProfile from a dict
endpoint_agent_ethernet_profile_from_dict = EndpointAgentEthernetProfile.from_dict(endpoint_agent_ethernet_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


