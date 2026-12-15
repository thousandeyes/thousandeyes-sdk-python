# EndpointAgentSelectorConfig

Agents selection object based on agentSelectorType.

## Composed model

`EndpointAgentSelectorConfig` is one of the following types. The value is stored in its `actual_instance` attribute.

- [EndpointAllAgentsSelectorConfig](EndpointAllAgentsSelectorConfig.md)
- [EndpointSpecificAgentsSelectorConfig](EndpointSpecificAgentsSelectorConfig.md)
- [EndpointAgentLabelsSelectorConfig](EndpointAgentLabelsSelectorConfig.md)
- [EndpointAgentTagsSelectorConfig](EndpointAgentTagsSelectorConfig.md)

The `agentSelectorType` property determines which type is used.

## Example

```python
from thousandeyes_sdk.endpoint_instant_tests.models.endpoint_agent_selector_config import EndpointAgentSelectorConfig

# Replace with a JSON object for EndpointAgentSelectorConfig that includes all required properties
json = "{}"
# create an instance of EndpointAgentSelectorConfig from a JSON string
endpoint_agent_selector_config_instance = EndpointAgentSelectorConfig.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_selector_config_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(endpoint_agent_selector_config_instance.actual_instance).__name__)
# wrap an instance of one of the types listed above
endpoint_agent_selector_config_wrapped = EndpointAgentSelectorConfig(actual_instance=endpoint_agent_selector_config_instance.actual_instance)

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_agent_selector_config_dict = endpoint_agent_selector_config_instance.to_dict()
# create an instance of EndpointAgentSelectorConfig from a dict
endpoint_agent_selector_config_from_dict = EndpointAgentSelectorConfig.from_dict(endpoint_agent_selector_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


