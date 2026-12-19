# ApiRequestAssertion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | [**ApiRequestAssertionName**](ApiRequestAssertionName.md) |  | [optional] 
**operator** | [**ApiRequestAssertionOperator**](ApiRequestAssertionOperator.md) |  | [optional] 
**value** | **str** | The value of the assertion. If name &#x3D; &#x60;status-code&#x60;, the status code to assert. If name &#x3D; &#x60;response-body&#x60;, the lookup value to assert. | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.api_request_assertion import ApiRequestAssertion

# Replace with a JSON object for ApiRequestAssertion that includes all required properties
json = "{}"
# create an instance of ApiRequestAssertion from a JSON string
api_request_assertion_instance = ApiRequestAssertion.from_json(json)
# print the JSON string representation of the object
print(api_request_assertion_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_request_assertion_dict = api_request_assertion_instance.to_dict()
# create an instance of ApiRequestAssertion from a dict
api_request_assertion_from_dict = ApiRequestAssertion.from_dict(api_request_assertion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


