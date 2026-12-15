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

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
api_catalog_provider_response_dict = api_catalog_provider_response_instance.to_dict()
# create an instance of ApiCatalogProviderResponse from a dict
api_catalog_provider_response_from_dict = ApiCatalogProviderResponse.from_dict(api_catalog_provider_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


