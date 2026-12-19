# OAuth

Use this only if you want to use OAuth as the authentication mechanism.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**test_url** | **str** | Target for the test. | [optional] 
**request_method** | [**RequestMethod**](RequestMethod.md) |  | [optional] 
**post_body** | **str** | Enter the OAuth body for the HTTP POST request in this field when using OAuth as the authentication mechanism. No special escaping is required. The value is saved only when &#x60;requestMethod&#x60; is set to &#x60;post&#x60;. | [optional] 
**headers** | **str** | Request headers used for OAuth. | [optional] 
**auth_type** | [**OAuthAuthType**](OAuthAuthType.md) |  | [optional] 
**username** | **str** | OAuth username | [optional] 
**password** | **str** | OAuth password | [optional] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.o_auth import OAuth

# Replace with a JSON object for OAuth that includes all required properties
json = "{}"
# create an instance of OAuth from a JSON string
o_auth_instance = OAuth.from_json(json)
# print the JSON string representation of the object
print(o_auth_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
o_auth_dict = o_auth_instance.to_dict()
# create an instance of OAuth from a dict
o_auth_from_dict = OAuth.from_dict(o_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


