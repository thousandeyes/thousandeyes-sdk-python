# ProviderLocation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**location** | **str** | The location covered by the Provider. | [optional] 
**interfaces_count** | **int** | The number of interfaces covered by the Provider at this location. | [optional] 

## Example

```python
from thousandeyes_sdk.internet_insights.models.provider_location import ProviderLocation

# Replace with a JSON object for ProviderLocation that includes all required properties
json = "{}"
# create an instance of ProviderLocation from a JSON string
provider_location_instance = ProviderLocation.from_json(json)
# print the JSON string representation of the object
print(provider_location_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
provider_location_dict = provider_location_instance.to_dict()
# create an instance of ProviderLocation from a dict
provider_location_from_dict = ProviderLocation.from_dict(provider_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


