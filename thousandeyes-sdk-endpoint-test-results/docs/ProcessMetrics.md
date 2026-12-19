# ProcessMetrics


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the process. | [optional] 
**pid** | **int** | The process ID. | [optional] 
**cpu** | **float** | The CPU usage by the process as a percentage (e.g., 0.5 for 50% CPU usage). | [optional] 
**memory_percentage** | **float** | The memory usage by the process as a percentage (e.g., 0.22 for 22%). | [optional] 
**memory_bytes** | **int** | The memory usage by the process in bytes. | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.process_metrics import ProcessMetrics

# Replace with a JSON object for ProcessMetrics that includes all required properties
json = "{}"
# create an instance of ProcessMetrics from a JSON string
process_metrics_instance = ProcessMetrics.from_json(json)
# print the JSON string representation of the object
print(process_metrics_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
process_metrics_dict = process_metrics_instance.to_dict()
# create an instance of ProcessMetrics from a dict
process_metrics_from_dict = ProcessMetrics.from_dict(process_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


