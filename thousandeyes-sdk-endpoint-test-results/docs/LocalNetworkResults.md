# LocalNetworkResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**local_networks** | [**List[LocalNetworkResult]**](LocalNetworkResult.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.local_network_results import LocalNetworkResults

# Replace with a JSON object for LocalNetworkResults that includes all required properties
json = "{}"
# create an instance of LocalNetworkResults from a JSON string
local_network_results_instance = LocalNetworkResults.from_json(json)
# print the JSON string representation of the object
print(local_network_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
local_network_results_dict = local_network_results_instance.to_dict()
# create an instance of LocalNetworkResults from a dict
local_network_results_from_dict = LocalNetworkResults.from_dict(local_network_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


