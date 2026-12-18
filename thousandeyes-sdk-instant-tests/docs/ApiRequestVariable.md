# ApiRequestVariable


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Variable name | [optional] 
**value** | **str** | The JSON path of data within the Response Body to assign to this variable. | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.api_request_variable import ApiRequestVariable

# Replace with a JSON object for ApiRequestVariable that includes all required properties
json = "{}"
# create an instance of ApiRequestVariable from a JSON string
api_request_variable_instance = ApiRequestVariable.from_json(json)
# print the JSON string representation of the object
print(api_request_variable_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_request_variable_dict = api_request_variable_instance.to_dict()
# create an instance of ApiRequestVariable from a dict
api_request_variable_from_dict = ApiRequestVariable.from_dict(api_request_variable_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


