# EndpointProxiesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**proxies** | [**List[EndpointProxy]**](EndpointProxy.md) | Proxy settings configured for endpoint agents. | 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.endpoint_proxies_response import EndpointProxiesResponse

# Replace with a JSON object for EndpointProxiesResponse that includes all required properties
json = "{}"
# create an instance of EndpointProxiesResponse from a JSON string
endpoint_proxies_response_instance = EndpointProxiesResponse.from_json(json)
# print the JSON string representation of the object
print(endpoint_proxies_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_proxies_response_dict = endpoint_proxies_response_instance.to_dict()
# create an instance of EndpointProxiesResponse from a dict
endpoint_proxies_response_from_dict = EndpointProxiesResponse.from_dict(endpoint_proxies_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


