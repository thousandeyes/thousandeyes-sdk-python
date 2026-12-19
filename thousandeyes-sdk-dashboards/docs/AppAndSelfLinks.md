# AppAndSelfLinks

A links object containing the ThousandEyes App link

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**app_link** | [**Link**](Link.md) |  | [optional] 
**var_self** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.app_and_self_links import AppAndSelfLinks

# Replace with a JSON object for AppAndSelfLinks that includes all required properties
json = "{}"
# create an instance of AppAndSelfLinks from a JSON string
app_and_self_links_instance = AppAndSelfLinks.from_json(json)
# print the JSON string representation of the object
print(app_and_self_links_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
app_and_self_links_dict = app_and_self_links_instance.to_dict()
# create an instance of AppAndSelfLinks from a dict
app_and_self_links_from_dict = AppAndSelfLinks.from_dict(app_and_self_links_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


