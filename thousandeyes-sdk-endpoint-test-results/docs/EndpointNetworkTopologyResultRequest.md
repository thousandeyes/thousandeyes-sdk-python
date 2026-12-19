# EndpointNetworkTopologyResultRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**threshold_filter** | [**EndpointNetworkTopologyThresholdFilter**](EndpointNetworkTopologyThresholdFilter.md) |  | [optional] 
**search_filters** | [**EndpointNetworkTopologyResultRequestFilter**](EndpointNetworkTopologyResultRequestFilter.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_network_topology_result_request import EndpointNetworkTopologyResultRequest

# Replace with a JSON object for EndpointNetworkTopologyResultRequest that includes all required properties
json = "{}"
# create an instance of EndpointNetworkTopologyResultRequest from a JSON string
endpoint_network_topology_result_request_instance = EndpointNetworkTopologyResultRequest.from_json(json)
# print the JSON string representation of the object
print(endpoint_network_topology_result_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_network_topology_result_request_dict = endpoint_network_topology_result_request_instance.to_dict()
# create an instance of EndpointNetworkTopologyResultRequest from a dict
endpoint_network_topology_result_request_from_dict = EndpointNetworkTopologyResultRequest.from_dict(endpoint_network_topology_result_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


