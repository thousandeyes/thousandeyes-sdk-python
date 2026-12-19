# OperationAssignments

A list of assigned operations. items contains the same IDs as operations.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[str]** |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]
**operations** | [**List[OperationReference]**](OperationReference.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.operation_assignments import OperationAssignments

# Replace with a JSON object for OperationAssignments that includes all required properties
json = "{}"
# create an instance of OperationAssignments from a JSON string
operation_assignments_instance = OperationAssignments.from_json(json)
# print the JSON string representation of the object
print(operation_assignments_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
operation_assignments_dict = operation_assignments_instance.to_dict()
# create an instance of OperationAssignments from a dict
operation_assignments_from_dict = OperationAssignments.from_dict(operation_assignments_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
