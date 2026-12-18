# Monitors


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**monitors** | [**List[Monitor]**](Monitor.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.bgp_monitors.models.monitors import Monitors

# Replace with a JSON object for Monitors that includes all required properties
json = "{}"
# create an instance of Monitors from a JSON string
monitors_instance = Monitors.from_json(json)
# print the JSON string representation of the object
print(monitors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
monitors_dict = monitors_instance.to_dict()
# create an instance of Monitors from a dict
monitors_from_dict = Monitors.from_dict(monitors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


