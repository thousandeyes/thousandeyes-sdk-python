# ApiRequestHeader


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | Request header key. | [optional] 
**value** | **str** | Request header value. Supports variables &#x60;{{variableName}}&#x60;. | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.api_request_header import ApiRequestHeader

# Replace with a JSON object for ApiRequestHeader that includes all required properties
json = "{}"
# create an instance of ApiRequestHeader from a JSON string
api_request_header_instance = ApiRequestHeader.from_json(json)
# print the JSON string representation of the object
print(api_request_header_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
api_request_header_dict = api_request_header_instance.to_dict()
# create an instance of ApiRequestHeader from a dict
api_request_header_from_dict = ApiRequestHeader.from_dict(api_request_header_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


