# OpenTelemetryMetricV1MetricExclusions

Metric names to exclude. An empty list excludes no metrics.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[V1MetricFilterName]**](V1MetricFilterName.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_metric_exclusions import OpenTelemetryMetricV1MetricExclusions

# Replace with a JSON object for OpenTelemetryMetricV1MetricExclusions that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV1MetricExclusions from a JSON string
open_telemetry_metric_v1_metric_exclusions_instance = OpenTelemetryMetricV1MetricExclusions.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v1_metric_exclusions_instance.to_json())

# convert the object into a dict
open_telemetry_metric_v1_metric_exclusions_dict = open_telemetry_metric_v1_metric_exclusions_instance.to_dict()
# create an instance of OpenTelemetryMetricV1MetricExclusions from a dict
open_telemetry_metric_v1_metric_exclusions_from_dict = OpenTelemetryMetricV1MetricExclusions.from_dict(open_telemetry_metric_v1_metric_exclusions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
