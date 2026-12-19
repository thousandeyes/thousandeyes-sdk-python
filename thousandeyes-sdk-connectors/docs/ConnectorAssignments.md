# ConnectorAssignments

A list of assigned connectors. items contains the same IDs as connectors.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | **List[str]** |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]
**connectors** | [**List[ConnectorReference]**](ConnectorReference.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.connector_assignments import ConnectorAssignments

# Replace with a JSON object for ConnectorAssignments that includes all required properties
json = "{}"
# create an instance of ConnectorAssignments from a JSON string
connector_assignments_instance = ConnectorAssignments.from_json(json)
# print the JSON string representation of the object
print(connector_assignments_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
connector_assignments_dict = connector_assignments_instance.to_dict()
# create an instance of ConnectorAssignments from a dict
connector_assignments_from_dict = ConnectorAssignments.from_dict(connector_assignments_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
