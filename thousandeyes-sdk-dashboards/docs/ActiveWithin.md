# ActiveWithin

Timespan in which alerts must have been active to appear in the widget.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **int** | Timespan value. | [optional] 
**unit** | [**LegacyDurationUnit**](LegacyDurationUnit.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.active_within import ActiveWithin

# Replace with a JSON object for ActiveWithin that includes all required properties
json = "{}"
# create an instance of ActiveWithin from a JSON string
active_within_instance = ActiveWithin.from_json(json)
# print the JSON string representation of the object
print(active_within_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
active_within_dict = active_within_instance.to_dict()
# create an instance of ActiveWithin from a dict
active_within_from_dict = ActiveWithin.from_dict(active_within_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


