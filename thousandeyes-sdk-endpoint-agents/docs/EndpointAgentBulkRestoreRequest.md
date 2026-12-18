# EndpointAgentBulkRestoreRequest

Agent IDs submitted for bulk restoration.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**agent_ids** | **List[str]** | Explicit agent IDs to restore, processed once per distinct ID. | 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_agent_bulk_restore_request import EndpointAgentBulkRestoreRequest

# Replace with a JSON object for EndpointAgentBulkRestoreRequest that includes all required properties
json = "{}"
# create an instance of EndpointAgentBulkRestoreRequest from a JSON string
endpoint_agent_bulk_restore_request_instance = EndpointAgentBulkRestoreRequest.from_json(json)
# print the JSON string representation of the object
print(endpoint_agent_bulk_restore_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_agent_bulk_restore_request_dict = endpoint_agent_bulk_restore_request_instance.to_dict()
# create an instance of EndpointAgentBulkRestoreRequest from a dict
endpoint_agent_bulk_restore_request_from_dict = EndpointAgentBulkRestoreRequest.from_dict(endpoint_agent_bulk_restore_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


