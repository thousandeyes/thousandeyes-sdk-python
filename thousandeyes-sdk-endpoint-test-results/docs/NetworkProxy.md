# NetworkProxy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bypass** | **str** | Proxy bypass expression. | [optional] [readonly] 
**proxy** | **str** | Proxy mode. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.network_proxy import NetworkProxy

# Replace with a JSON object for NetworkProxy that includes all required properties
json = "{}"
# create an instance of NetworkProxy from a JSON string
network_proxy_instance = NetworkProxy.from_json(json)
# print the JSON string representation of the object
print(network_proxy_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
network_proxy_dict = network_proxy_instance.to_dict()
# create an instance of NetworkProxy from a dict
network_proxy_from_dict = NetworkProxy.from_dict(network_proxy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


