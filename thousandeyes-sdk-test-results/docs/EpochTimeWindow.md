# EpochTimeWindow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | Epoch time (seconds) indicating the start time of the round | [optional] [readonly] 
**end_time** | **int** | Epoch time (seconds) indicating the end time of the round | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.test_results.models.epoch_time_window import EpochTimeWindow

# Replace with a JSON object for EpochTimeWindow that includes all required properties
json = "{}"
# create an instance of EpochTimeWindow from a JSON string
epoch_time_window_instance = EpochTimeWindow.from_json(json)
# print the JSON string representation of the object
print(epoch_time_window_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
epoch_time_window_dict = epoch_time_window_instance.to_dict()
# create an instance of EpochTimeWindow from a dict
epoch_time_window_from_dict = EpochTimeWindow.from_dict(epoch_time_window_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


