# EndpointAgentLabelsSelectorConfig

Agent labels selection object.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_selector_type** | **str** |  | 
**max_machines** | **int** | Maximum number of agents which can execute the test. | [optional] [default to 25]
**endpoint_agent_labels** | **List[str]** | Deprecated. Use &#x60;tagIds&#x60; instead.  List of endpoint agent label IDs (obtained from &#x60;/endpoint/labels&#x60; endpoint), required when &#x60;agentSelectorType&#x60; is set to &#x60;agent-labels&#x60;.  | [optional] 
**tag_ids** | **List[str]** | List of tag IDs (obtained from &#x60;/tags&#x60; endpoint). | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_instant_tests.models.endpoint_agent_labels_selector_config import EndpointAgentLabelsSelectorConfig

# Replace with a JSON object for EndpointAgentLabelsSelectorConfig that includes all required properties
json = "{}"
# create an instance of EndpointAgentLabelsSelectorConfig from a JSON string
endpoint_agent_labels_selector_config_instance = EndpointAgentLabelsSelectorConfig.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_labels_selector_config_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_agent_labels_selector_config_dict = endpoint_agent_labels_selector_config_instance.to_dict()
# create an instance of EndpointAgentLabelsSelectorConfig from a dict
endpoint_agent_labels_selector_config_from_dict = EndpointAgentLabelsSelectorConfig.from_dict(endpoint_agent_labels_selector_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


