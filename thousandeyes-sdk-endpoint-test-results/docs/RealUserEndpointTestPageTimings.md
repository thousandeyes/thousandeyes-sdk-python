# RealUserEndpointTestPageTimings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**on_content_load** | **int** | DOM load time in milliseconds. | [optional] [readonly] 
**on_load** | **int** | Page load time in milliseconds. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.real_user_endpoint_test_page_timings import RealUserEndpointTestPageTimings

# Replace with a JSON object for RealUserEndpointTestPageTimings that includes all required properties
json = "{}"
# create an instance of RealUserEndpointTestPageTimings from a JSON string
real_user_endpoint_test_page_timings_instance = RealUserEndpointTestPageTimings.from_json(json)
# print the JSON string representation of the object
print(real_user_endpoint_test_page_timings_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
real_user_endpoint_test_page_timings_dict = real_user_endpoint_test_page_timings_instance.to_dict()
# create an instance of RealUserEndpointTestPageTimings from a dict
real_user_endpoint_test_page_timings_from_dict = RealUserEndpointTestPageTimings.from_dict(real_user_endpoint_test_page_timings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


