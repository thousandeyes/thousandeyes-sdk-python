# EndpointAgentRestoreResult

Restoration outcome for one distinct requested agent ID.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_id** | **str** | Agent ID echoed from the request, including IDs that do not identify an existing agent. | [readonly] 
**status** | **int** | Per-agent HTTP status: 202 accepted, 200 already active, 404 not found, 409 not recoverable, or 403 license or account capacity exhausted.  | [readonly] 
**detail** | **str** | Human-readable explanation of the outcome. | [readonly] 
**code** | [**EndpointAgentRestoreErrorCode**](EndpointAgentRestoreErrorCode.md) |  | [optional] 
**links** | [**EndpointAgentRestoreLinks**](EndpointAgentRestoreLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_restore_result import EndpointAgentRestoreResult

# Replace with a JSON object for EndpointAgentRestoreResult that includes all required properties
json = "{}"
# create an instance of EndpointAgentRestoreResult from a JSON string
endpoint_agent_restore_result_instance = EndpointAgentRestoreResult.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_restore_result_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_agent_restore_result_dict = endpoint_agent_restore_result_instance.to_dict()
# create an instance of EndpointAgentRestoreResult from a dict
endpoint_agent_restore_result_from_dict = EndpointAgentRestoreResult.from_dict(endpoint_agent_restore_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


