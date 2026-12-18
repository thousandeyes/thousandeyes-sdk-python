# TagBulkCreateError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag** | [**Dict[str, TagInfo]**](TagInfo.md) |  | [optional] 
**response_code** | **int** | HTTP response code. | [optional] 
**message** | **str** | Status or error message. | [optional] 
**errors** | [**List[ValidationErrorItem]**](ValidationErrorItem.md) | Structured error details for this item. For duplicate tags, includes one entry for each distinct matching tag ID, with &#x60;field&#x60; set to &#x60;tagId&#x60; and the ID returned in &#x60;message&#x60;. Omitted for failures that do not include structured error details. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.tags.models.tag_bulk_create_error import TagBulkCreateError

# Replace with a JSON object for TagBulkCreateError that includes all required properties
json = "{}"
# create an instance of TagBulkCreateError from a JSON string
tag_bulk_create_error_instance = TagBulkCreateError.from_json(json)
# print the JSON string representation of the object
print(tag_bulk_create_error_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
tag_bulk_create_error_dict = tag_bulk_create_error_instance.to_dict()
# create an instance of TagBulkCreateError from a dict
tag_bulk_create_error_from_dict = TagBulkCreateError.from_dict(tag_bulk_create_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


