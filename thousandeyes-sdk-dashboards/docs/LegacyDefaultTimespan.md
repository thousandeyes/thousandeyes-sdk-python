# LegacyDefaultTimespan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timespan_duration** | **int** | Relative timespan in seconds. | [optional] 
**timespan_start** | **str** | UTC start date of the timespan range. | [optional] 
**timespan_end** | **str** | UTC end date of the timespan range. | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.legacy_default_timespan import LegacyDefaultTimespan

# Replace with a JSON object for LegacyDefaultTimespan that includes all required properties
json = "{}"
# create an instance of LegacyDefaultTimespan from a JSON string
legacy_default_timespan_instance = LegacyDefaultTimespan.from_json(json)
# print the JSON string representation of the object
print(legacy_default_timespan_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
legacy_default_timespan_dict = legacy_default_timespan_instance.to_dict()
# create an instance of LegacyDefaultTimespan from a dict
legacy_default_timespan_from_dict = LegacyDefaultTimespan.from_dict(legacy_default_timespan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


