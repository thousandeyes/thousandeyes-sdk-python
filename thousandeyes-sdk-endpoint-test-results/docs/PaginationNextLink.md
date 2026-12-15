# PaginationNextLink

A links object containing a related link for forward pagination.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**next** | [**Link**](Link.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.pagination_next_link import PaginationNextLink

# Replace with a JSON object for PaginationNextLink that includes all required properties
json = "{}"
# create an instance of PaginationNextLink from a JSON string
pagination_next_link_instance = PaginationNextLink.from_json(json)
# print the JSON string representation of the object
print(pagination_next_link_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
pagination_next_link_dict = pagination_next_link_instance.to_dict()
# create an instance of PaginationNextLink from a dict
pagination_next_link_from_dict = PaginationNextLink.from_dict(pagination_next_link_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


