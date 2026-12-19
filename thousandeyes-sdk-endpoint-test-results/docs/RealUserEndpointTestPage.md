# RealUserEndpointTestPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page_id** | **str** | Web page ID. The page ID is unique only within an endpoint real user test. | [optional] [readonly] 
**page_title** | **str** | Web page title. | [optional] [readonly] 
**page_url** | **str** | Web page url | [optional] [readonly] 
**load_date** | **datetime** | UTC date when page load started (ISO date-time format). | [optional] [readonly] 
**response_code** | **int** | HTTP response code. | [optional] [readonly] 
**page_timings** | [**RealUserEndpointTestPageTimings**](RealUserEndpointTestPageTimings.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.real_user_endpoint_test_page import RealUserEndpointTestPage

# Replace with a JSON object for RealUserEndpointTestPage that includes all required properties
json = "{}"
# create an instance of RealUserEndpointTestPage from a JSON string
real_user_endpoint_test_page_instance = RealUserEndpointTestPage.from_json(json)
# print the JSON string representation of the object
print(real_user_endpoint_test_page_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
real_user_endpoint_test_page_dict = real_user_endpoint_test_page_instance.to_dict()
# create an instance of RealUserEndpointTestPage from a dict
real_user_endpoint_test_page_from_dict = RealUserEndpointTestPage.from_dict(real_user_endpoint_test_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


