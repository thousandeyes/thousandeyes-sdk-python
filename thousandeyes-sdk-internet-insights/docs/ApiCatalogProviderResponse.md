# ApiCatalogProviderResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**providers** | [**List[ApiCatalogProvider]**](ApiCatalogProvider.md) | List of catalog providers. | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.internet_insights.models.api_catalog_provider_response import ApiCatalogProviderResponse

# Replace with a JSON object for ApiCatalogProviderResponse that includes all required properties
json = "{}"
# create an instance of ApiCatalogProviderResponse from a JSON string
api_catalog_provider_response_instance = ApiCatalogProviderResponse.from_json(json)
# print the JSON string representation of the object
print(api_catalog_provider_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_catalog_provider_response_dict = api_catalog_provider_response_instance.to_dict()
# create an instance of ApiCatalogProviderResponse from a dict
api_catalog_provider_response_from_dict = ApiCatalogProviderResponse.from_dict(api_catalog_provider_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


