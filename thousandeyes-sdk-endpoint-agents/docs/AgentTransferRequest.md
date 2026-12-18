# AgentTransferRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to_aid** | **str** | A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.agent_transfer_request import AgentTransferRequest

# Replace with a JSON object for AgentTransferRequest that includes all required properties
json = "{}"
# create an instance of AgentTransferRequest from a JSON string
agent_transfer_request_instance = AgentTransferRequest.from_json(json)
# print the JSON string representation of the object
print(agent_transfer_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
agent_transfer_request_dict = agent_transfer_request_instance.to_dict()
# create an instance of AgentTransferRequest from a dict
agent_transfer_request_from_dict = AgentTransferRequest.from_dict(agent_transfer_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


