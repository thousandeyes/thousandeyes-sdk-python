# OpenTelemetryMetricV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryMetricV2Source]**](OpenTelemetryMetricV2Source.md) | The sources to export. At least one source is required. web-rtc and connected-device use account-group scope and are not restricted by selectors. test-result uses either test selector group; local-network uses endpointAgents. Selecting both with only test IDs exports no local-network data. |
**selectors** | [**OpenTelemetryMetricV2Selectors**](OpenTelemetryMetricV2Selectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_input import OpenTelemetryMetricV2Input

# Replace with a JSON object for OpenTelemetryMetricV2Input that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2Input from a JSON string
open_telemetry_metric_v2_input_instance = OpenTelemetryMetricV2Input.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_input_instance.to_json())

# convert the object into a dict
open_telemetry_metric_v2_input_dict = open_telemetry_metric_v2_input_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Input from a dict
open_telemetry_metric_v2_input_from_dict = OpenTelemetryMetricV2Input.from_dict(open_telemetry_metric_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
