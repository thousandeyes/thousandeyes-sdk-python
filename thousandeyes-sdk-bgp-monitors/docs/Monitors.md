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

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
monitors_dict = monitors_instance.to_dict()
# create an instance of Monitors from a dict
monitors_from_dict = Monitors.from_dict(monitors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


