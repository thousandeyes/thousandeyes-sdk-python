# TagBulkCreateError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | [**Dict[str, TagInfo]**](TagInfo.md) |  | [optional] 
**response_code** | **int** | HTTP response code. | [optional] 
**message** | **str** | Status or error message. | [optional] 

## Example

```python
from thousandeyes_sdk.tags.models.tag_bulk_create_error import TagBulkCreateError

# Replace with a JSON object for TagBulkCreateError that includes all required properties
json = "{}"
# create an instance of TagBulkCreateError from a JSON string
tag_bulk_create_error_instance = TagBulkCreateError.from_json(json)
# print the JSON string representation of the object
print(tag_bulk_create_error_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
tag_bulk_create_error_dict = tag_bulk_create_error_instance.to_dict()
# create an instance of TagBulkCreateError from a dict
tag_bulk_create_error_from_dict = TagBulkCreateError.from_dict(tag_bulk_create_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


