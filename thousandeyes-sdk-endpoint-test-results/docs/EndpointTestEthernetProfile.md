# EndpointTestEthernetProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**link_speed** | **int** | Ethernet profile link speed | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_test_ethernet_profile import EndpointTestEthernetProfile

# Replace with a JSON object for EndpointTestEthernetProfile that includes all required properties
json = "{}"
# create an instance of EndpointTestEthernetProfile from a JSON string
endpoint_test_ethernet_profile_instance = EndpointTestEthernetProfile.from_json(json)
# print the JSON string representation of the object
print(endpoint_test_ethernet_profile_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_test_ethernet_profile_dict = endpoint_test_ethernet_profile_instance.to_dict()
# create an instance of EndpointTestEthernetProfile from a dict
endpoint_test_ethernet_profile_from_dict = EndpointTestEthernetProfile.from_dict(endpoint_test_ethernet_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


