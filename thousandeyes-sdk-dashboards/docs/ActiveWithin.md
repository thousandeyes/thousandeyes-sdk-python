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

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
active_within_dict = active_within_instance.to_dict()
# create an instance of ActiveWithin from a dict
active_within_from_dict = ActiveWithin.from_dict(active_within_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


