# BulkTagAssignments


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tags** | [**List[BulkTagAssignment]**](BulkTagAssignment.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.tags.models.bulk_tag_assignments import BulkTagAssignments

# Replace with a JSON object for BulkTagAssignments that includes all required properties
json = "{}"
# create an instance of BulkTagAssignments from a JSON string
bulk_tag_assignments_instance = BulkTagAssignments.from_json(json)
# print the JSON string representation of the object
print(bulk_tag_assignments_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
bulk_tag_assignments_dict = bulk_tag_assignments_instance.to_dict()
# create an instance of BulkTagAssignments from a dict
bulk_tag_assignments_from_dict = BulkTagAssignments.from_dict(bulk_tag_assignments_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


