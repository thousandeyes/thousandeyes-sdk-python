# TestAgentRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** | The agent ID. Get &#x60;agentId&#x60; from &#x60;/agents&#x60; endpoint. | 

## Example

```python
from thousandeyes_sdk.tests.models.test_agent_request import TestAgentRequest

# Replace with a JSON object for TestAgentRequest that includes all required properties
json = "{}"
# create an instance of TestAgentRequest from a JSON string
test_agent_request_instance = TestAgentRequest.from_json(json)
# print the JSON string representation of the object
print(test_agent_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
test_agent_request_dict = test_agent_request_instance.to_dict()
# create an instance of TestAgentRequest from a dict
test_agent_request_from_dict = TestAgentRequest.from_dict(test_agent_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


