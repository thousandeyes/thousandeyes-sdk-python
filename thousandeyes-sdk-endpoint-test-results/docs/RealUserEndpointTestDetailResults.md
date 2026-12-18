# RealUserEndpointTestDetailResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[RealUserEndpointTestDetail]**](RealUserEndpointTestDetail.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.real_user_endpoint_test_detail_results import RealUserEndpointTestDetailResults

# Replace with a JSON object for RealUserEndpointTestDetailResults that includes all required properties
json = "{}"
# create an instance of RealUserEndpointTestDetailResults from a JSON string
real_user_endpoint_test_detail_results_instance = RealUserEndpointTestDetailResults.from_json(json)
# print the JSON string representation of the object
print(real_user_endpoint_test_detail_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
real_user_endpoint_test_detail_results_dict = real_user_endpoint_test_detail_results_instance.to_dict()
# create an instance of RealUserEndpointTestDetailResults from a dict
real_user_endpoint_test_detail_results_from_dict = RealUserEndpointTestDetailResults.from_dict(real_user_endpoint_test_detail_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


