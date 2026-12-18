# ConnectionString


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connection_string** | **str** | The connection string is used for some integrations and other client types.  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_agents.models.connection_string import ConnectionString

# Replace with a JSON object for ConnectionString that includes all required properties
json = "{}"
# create an instance of ConnectionString from a JSON string
connection_string_instance = ConnectionString.from_json(json)
# print the JSON string representation of the object
print(connection_string_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
connection_string_dict = connection_string_instance.to_dict()
# create an instance of ConnectionString from a dict
connection_string_from_dict = ConnectionString.from_dict(connection_string_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


