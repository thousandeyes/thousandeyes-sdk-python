# BulkTagResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tags** | [**List[Tag]**](Tag.md) |  | [optional] 
**errors** | [**List[TagBulkCreateError]**](TagBulkCreateError.md) |  | [optional] [readonly] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tags.models.bulk_tag_response import BulkTagResponse

# Replace with a JSON object for BulkTagResponse that includes all required properties
json = "{}"
# create an instance of BulkTagResponse from a JSON string
bulk_tag_response_instance = BulkTagResponse.from_json(json)
# print the JSON string representation of the object
print(bulk_tag_response_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
bulk_tag_response_dict = bulk_tag_response_instance.to_dict()
# create an instance of BulkTagResponse from a dict
bulk_tag_response_from_dict = BulkTagResponse.from_dict(bulk_tag_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


