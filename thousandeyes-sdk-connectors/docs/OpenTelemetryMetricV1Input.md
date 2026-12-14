# OpenTelemetryMetricV1Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryMetricV1Source]**](OpenTelemetryMetricV1Source.md) | The sources to export. At least one source is required. test-result uses either test selector group. |
**selectors** | [**OpenTelemetryMetricV1Selectors**](OpenTelemetryMetricV1Selectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_input import OpenTelemetryMetricV1Input

# Replace with a JSON object for OpenTelemetryMetricV1Input that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV1Input from a JSON string
open_telemetry_metric_v1_input_instance = OpenTelemetryMetricV1Input.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v1_input_instance.to_json())

# convert the object into a dict
open_telemetry_metric_v1_input_dict = open_telemetry_metric_v1_input_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Input from a dict
open_telemetry_metric_v1_input_from_dict = OpenTelemetryMetricV1Input.from_dict(open_telemetry_metric_v1_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
