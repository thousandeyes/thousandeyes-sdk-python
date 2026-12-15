# EndpointAgentRestoreLinks

Link to inspect the agent for accepted or already-active outcomes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_restore_links import EndpointAgentRestoreLinks

# Replace with a JSON object for EndpointAgentRestoreLinks that includes all required properties
json = "{}"
# create an instance of EndpointAgentRestoreLinks from a JSON string
endpoint_agent_restore_links_instance = EndpointAgentRestoreLinks.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_restore_links_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_agent_restore_links_dict = endpoint_agent_restore_links_instance.to_dict()
# create an instance of EndpointAgentRestoreLinks from a dict
endpoint_agent_restore_links_from_dict = EndpointAgentRestoreLinks.from_dict(endpoint_agent_restore_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


