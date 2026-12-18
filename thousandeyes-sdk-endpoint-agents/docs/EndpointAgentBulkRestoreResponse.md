# EndpointAgentBulkRestoreResponse

Per-agent results for a bulk restore request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[EndpointAgentRestoreResult]**](EndpointAgentRestoreResult.md) | One outcome per distinct requested agent, in request order. | [readonly] 
**links** | [**SelfLinks**](SelfLinks.md) |  | 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_bulk_restore_response import EndpointAgentBulkRestoreResponse

# Replace with a JSON object for EndpointAgentBulkRestoreResponse that includes all required properties
json = "{}"
# create an instance of EndpointAgentBulkRestoreResponse from a JSON string
endpoint_agent_bulk_restore_response_instance = EndpointAgentBulkRestoreResponse.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_bulk_restore_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_agent_bulk_restore_response_dict = endpoint_agent_bulk_restore_response_instance.to_dict()
# create an instance of EndpointAgentBulkRestoreResponse from a dict
endpoint_agent_bulk_restore_response_from_dict = EndpointAgentBulkRestoreResponse.from_dict(endpoint_agent_bulk_restore_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


