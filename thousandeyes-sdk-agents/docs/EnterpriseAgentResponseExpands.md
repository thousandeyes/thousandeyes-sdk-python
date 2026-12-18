# EnterpriseAgentResponseExpands


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**test_ids** | **List[int]** | List of test IDs assigned to the agent. | [optional] [readonly] 
**tests** | [**List[SimpleTest]**](SimpleTest.md) | List of tests. See &#x60;/tests&#x60; for more information. | [optional] 
**notification_rules** | [**List[NotificationRules]**](NotificationRules.md) | List of notification rule objects configured on agent | [optional] 
**labels** | [**List[AgentLabel]**](AgentLabel.md) | List of labels. See &#x60;/labels&#x60; for more information. | [optional] [readonly] 
**tags** | [**List[AgentTag]**](AgentTag.md) | List of tags. See &#x60;/tags&#x60; for more information. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.agents.models.enterprise_agent_response_expands import EnterpriseAgentResponseExpands

# Replace with a JSON object for EnterpriseAgentResponseExpands that includes all required properties
json = "{}"
# create an instance of EnterpriseAgentResponseExpands from a JSON string
enterprise_agent_response_expands_instance = EnterpriseAgentResponseExpands.from_json(json)
# print the JSON string representation of the object
print(enterprise_agent_response_expands_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
enterprise_agent_response_expands_dict = enterprise_agent_response_expands_instance.to_dict()
# create an instance of EnterpriseAgentResponseExpands from a dict
enterprise_agent_response_expands_from_dict = EnterpriseAgentResponseExpands.from_dict(enterprise_agent_response_expands_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


