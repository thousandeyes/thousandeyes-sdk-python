# EndpointAgentUpdate

Properties that can be updated for an Endpoint Agent. The `embed-wireless-advantage` and `embed-wireless-essentials` license types cannot be assigned through this endpoint. Requests that specify either license type are rejected. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | New agent name. | [optional] 
**license_type** | [**AgentLicenseType**](AgentLicenseType.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_update import EndpointAgentUpdate

# Replace with a JSON object for EndpointAgentUpdate that includes all required properties
json = "{}"
# create an instance of EndpointAgentUpdate from a JSON string
endpoint_agent_update_instance = EndpointAgentUpdate.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_update_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_agent_update_dict = endpoint_agent_update_instance.to_dict()
# create an instance of EndpointAgentUpdate from a dict
endpoint_agent_update_from_dict = EndpointAgentUpdate.from_dict(endpoint_agent_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


