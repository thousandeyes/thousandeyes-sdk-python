# EndpointAgentToServerInstantTest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_selector_type** | [**EndpointTestAgentSelectorType**](EndpointTestAgentSelectorType.md) |  | [optional] 
**agents** | **List[str]** | List of endpoint agent IDs (obtained from &#x60;/endpoint/agents&#x60; endpoint). Required when &#x60;agentSelectorType&#x60; is set to &#x60;specific-agent&#x60;. | [optional] 
**endpoint_agent_labels** | **List[str]** | Deprecated. Use &#x60;tagIds&#x60; instead.  List of endpoint agent label IDs (obtained from &#x60;/endpoint/labels&#x60; endpoint), required when &#x60;agentSelectorType&#x60; is set to &#x60;agent-labels&#x60;.  | [optional] 
**tag_ids** | **List[str]** | List of tag IDs (obtained from &#x60;/tags&#x60; endpoint). | [optional] 
**max_machines** | **int** | Maximum number of agents which can execute the test. | [optional] [default to 25]
**test_name** | **str** | Name of the test. | 
**ip_version** | [**EndpointIpVersionIn**](EndpointIpVersionIn.md) |  | [optional] 
**server_name** | **str** | A server address without a protocol or IP address. **Deprecated, use &#x60;server&#x60; instead**. | [optional] 
**server** | **str** | Target domain name or IP address. | 
**port** | **int** | Port number. | [optional] [default to 443]

## Example

```python
from thousandeyes_sdk.endpoint_instant_tests.models.endpoint_agent_to_server_instant_test import EndpointAgentToServerInstantTest

# Replace with a JSON object for EndpointAgentToServerInstantTest that includes all required properties
json = "{}"
# create an instance of EndpointAgentToServerInstantTest from a JSON string
endpoint_agent_to_server_instant_test_instance = EndpointAgentToServerInstantTest.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_to_server_instant_test_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_agent_to_server_instant_test_dict = endpoint_agent_to_server_instant_test_instance.to_dict()
# create an instance of EndpointAgentToServerInstantTest from a dict
endpoint_agent_to_server_instant_test_from_dict = EndpointAgentToServerInstantTest.from_dict(endpoint_agent_to_server_instant_test_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


