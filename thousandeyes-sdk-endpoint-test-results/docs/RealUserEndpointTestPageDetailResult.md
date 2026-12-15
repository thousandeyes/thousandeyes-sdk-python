# RealUserEndpointTestPageDetailResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**har** | **object** | A HAR object according to the [HTTP Archive 1.2 specifications](http://www.softwareishard.com/blog/har-12-spec/), with an additional &#x60;systemMetrics&#x60; property. | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.real_user_endpoint_test_page_detail_result import RealUserEndpointTestPageDetailResult

# Replace with a JSON object for RealUserEndpointTestPageDetailResult that includes all required properties
json = "{}"
# create an instance of RealUserEndpointTestPageDetailResult from a JSON string
real_user_endpoint_test_page_detail_result_instance = RealUserEndpointTestPageDetailResult.from_json(json)
# print the JSON string representation of the object
print(real_user_endpoint_test_page_detail_result_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
real_user_endpoint_test_page_detail_result_dict = real_user_endpoint_test_page_detail_result_instance.to_dict()
# create an instance of RealUserEndpointTestPageDetailResult from a dict
real_user_endpoint_test_page_detail_result_from_dict = RealUserEndpointTestPageDetailResult.from_dict(real_user_endpoint_test_page_detail_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


