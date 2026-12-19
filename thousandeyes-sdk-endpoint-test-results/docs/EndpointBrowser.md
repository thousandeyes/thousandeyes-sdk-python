# EndpointBrowser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Browser name. | [optional] [readonly] 
**version** | **str** | Browser version. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_browser import EndpointBrowser

# Replace with a JSON object for EndpointBrowser that includes all required properties
json = "{}"
# create an instance of EndpointBrowser from a JSON string
endpoint_browser_instance = EndpointBrowser.from_json(json)
# print the JSON string representation of the object
print(endpoint_browser_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_browser_dict = endpoint_browser_instance.to_dict()
# create an instance of EndpointBrowser from a dict
endpoint_browser_from_dict = EndpointBrowser.from_dict(endpoint_browser_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


