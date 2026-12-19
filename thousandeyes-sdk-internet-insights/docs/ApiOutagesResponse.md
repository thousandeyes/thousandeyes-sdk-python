# ApiOutagesResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**outages** | [**List[ApiOutage]**](ApiOutage.md) | List of application outages. | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.internet_insights.models.api_outages_response import ApiOutagesResponse

# Replace with a JSON object for ApiOutagesResponse that includes all required properties
json = "{}"
# create an instance of ApiOutagesResponse from a JSON string
api_outages_response_instance = ApiOutagesResponse.from_json(json)
# print the JSON string representation of the object
print(api_outages_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_outages_response_dict = api_outages_response_instance.to_dict()
# create an instance of ApiOutagesResponse from a dict
api_outages_response_from_dict = ApiOutagesResponse.from_dict(api_outages_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


