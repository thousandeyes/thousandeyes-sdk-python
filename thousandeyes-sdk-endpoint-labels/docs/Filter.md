# Filter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | [**FilterType**](FilterType.md) |  | [optional] 
**values** | **List[str]** |  | [optional] 
**mode** | [**LabelFilterMode**](LabelFilterMode.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_labels.models.filter import Filter

# Replace with a JSON object for Filter that includes all required properties
json = "{}"
# create an instance of Filter from a JSON string
filter_instance = Filter.from_json(json)
# print the JSON string representation of the object
print(filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
filter_dict = filter_instance.to_dict()
# create an instance of Filter from a dict
filter_from_dict = Filter.from_dict(filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


