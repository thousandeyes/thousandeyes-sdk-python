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

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
real_user_endpoint_test_page_detail_result_dict = real_user_endpoint_test_page_detail_result_instance.to_dict()
# create an instance of RealUserEndpointTestPageDetailResult from a dict
real_user_endpoint_test_page_detail_result_from_dict = RealUserEndpointTestPageDetailResult.from_dict(real_user_endpoint_test_page_detail_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


