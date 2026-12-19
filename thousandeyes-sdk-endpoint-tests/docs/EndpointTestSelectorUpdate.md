# EndpointTestSelectorUpdate

Optional agent selection updates. Omitted fields retain existing values. A null value for agents, tagIds, or maxMachines is treated as omitted. Supplied arrays replace the selection. When changing modes, provide agents for specific-agents or tagIds for agent-tags.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_selector_type** | [**EndpointTestPatchAgentSelectorType**](EndpointTestPatchAgentSelectorType.md) |  | [optional] 
**agents** | **List[str]** | Replacement agent UUIDs. Only valid for specific-agents. | [optional] 
**tag_ids** | **List[str]** | Replacement tag IDs, resolved in the caller&#39;s account group. Only valid for agent-tags, or an existing tag selector when the type is omitted. | [optional] 
**max_machines** | **int** | Maximum number of agents executing the test, subject to the account&#39;s scheduled or dynamic test limit. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_tests.models.endpoint_test_selector_update import EndpointTestSelectorUpdate

# Replace with a JSON object for EndpointTestSelectorUpdate that includes all required properties
json = "{}"
# create an instance of EndpointTestSelectorUpdate from a JSON string
endpoint_test_selector_update_instance = EndpointTestSelectorUpdate.from_json(json)
# print the JSON string representation of the object
print(endpoint_test_selector_update_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_test_selector_update_dict = endpoint_test_selector_update_instance.to_dict()
# create an instance of EndpointTestSelectorUpdate from a dict
endpoint_test_selector_update_from_dict = EndpointTestSelectorUpdate.from_dict(endpoint_test_selector_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


