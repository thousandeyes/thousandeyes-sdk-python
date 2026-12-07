# OpenTelemetryMetricV2MetricExclusions

Metric names excluded from export, using this data model's generated catalog. Omitted/null/[] means no exclusions.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[V2MetricFilterName]**](V2MetricFilterName.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_metric_exclusions import OpenTelemetryMetricV2MetricExclusions

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV2MetricExclusions from a JSON string
open_telemetry_metric_v2_metric_exclusions_instance = OpenTelemetryMetricV2MetricExclusions.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV2MetricExclusions.to_json())

# convert the object into a dict
open_telemetry_metric_v2_metric_exclusions_dict = open_telemetry_metric_v2_metric_exclusions_instance.to_dict()
# create an instance of OpenTelemetryMetricV2MetricExclusions from a dict
open_telemetry_metric_v2_metric_exclusions_from_dict = OpenTelemetryMetricV2MetricExclusions.from_dict(open_telemetry_metric_v2_metric_exclusions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
