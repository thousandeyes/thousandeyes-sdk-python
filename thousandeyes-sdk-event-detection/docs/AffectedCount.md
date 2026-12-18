# AffectedCount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** | The total number affected. | [optional] [readonly] 
**in_account_group** | **int** | Indicates if in the affected account group. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.affected_count import AffectedCount

# Replace with a JSON object for AffectedCount that includes all required properties
json = "{}"
# create an instance of AffectedCount from a JSON string
affected_count_instance = AffectedCount.from_json(json)
# print the JSON string representation of the object
print(affected_count_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
affected_count_dict = affected_count_instance.to_dict()
# create an instance of AffectedCount from a dict
affected_count_from_dict = AffectedCount.from_dict(affected_count_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


