# ConnectorReference

An assigned connector. Resource links are included when available.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The connector ID. |
**type** | **str** | The connector type. |
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.connector_reference import ConnectorReference

# Replace with a JSON object for ConnectorReference that includes all required properties
json = "{}"
# create an instance of ConnectorReference from a JSON string
connector_reference_instance = ConnectorReference.from_json(json)
# print the JSON string representation of the object
print(connector_reference_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
connector_reference_dict = connector_reference_instance.to_dict()
# create an instance of ConnectorReference from a dict
connector_reference_from_dict = ConnectorReference.from_dict(connector_reference_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
