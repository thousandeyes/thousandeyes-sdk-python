# ListEndpointAgentsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_agents** | **int** | The total number of agents. | [optional] 
**agents** | [**List[EndpointAgent]**](EndpointAgent.md) |  | [optional] 
**links** | [**PaginationNextAndSelfLink**](PaginationNextAndSelfLink.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.list_endpoint_agents_response import ListEndpointAgentsResponse

# Replace with a JSON object for ListEndpointAgentsResponse that includes all required properties
json = "{}"
# create an instance of ListEndpointAgentsResponse from a JSON string
list_endpoint_agents_response_instance = ListEndpointAgentsResponse.from_json(json)
# print the JSON string representation of the object
print(list_endpoint_agents_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
list_endpoint_agents_response_dict = list_endpoint_agents_response_instance.to_dict()
# create an instance of ListEndpointAgentsResponse from a dict
list_endpoint_agents_response_from_dict = ListEndpointAgentsResponse.from_dict(list_endpoint_agents_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


