# OperationReference

An assigned operation. Resource links are included when available.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The operation ID. |
**type** | **str** | The operation type. |
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.operation_reference import OperationReference

# Replace with a JSON object for OperationReference that includes all required properties
json = "{}"
# create an instance of OperationReference from a JSON string
operation_reference_instance = OperationReference.from_json(json)
# print the JSON string representation of the object
print(operation_reference_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
operation_reference_dict = operation_reference_instance.to_dict()
# create an instance of OperationReference from a dict
operation_reference_from_dict = OperationReference.from_dict(operation_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
