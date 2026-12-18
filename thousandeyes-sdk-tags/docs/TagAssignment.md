# TagAssignment


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assignments** | [**List[Assignment]**](Assignment.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tags.models.tag_assignment import TagAssignment

# Replace with a JSON object for TagAssignment that includes all required properties
json = "{}"
# create an instance of TagAssignment from a JSON string
tag_assignment_instance = TagAssignment.from_json(json)
# print the JSON string representation of the object
print(tag_assignment_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
tag_assignment_dict = tag_assignment_instance.to_dict()
# create an instance of TagAssignment from a dict
tag_assignment_from_dict = TagAssignment.from_dict(tag_assignment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


