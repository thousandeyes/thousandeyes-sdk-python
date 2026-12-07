# OpenTelemetryMetricV1Filter

Existing filter capabilities for this signal/version. Omitted/null children and lists impose no corresponding restriction. Metric exclusions are supported only for metric Operations.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes_filter** | [**OpenTelemetryMetricV1AttributeExclusions**](OpenTelemetryMetricV1AttributeExclusions.md) |  | [optional]
**test_types_filter** | [**OpenTelemetryTestTypesFilter**](OpenTelemetryTestTypesFilter.md) |  | [optional]
**metrics_filter** | [**OpenTelemetryMetricV1MetricExclusions**](OpenTelemetryMetricV1MetricExclusions.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_filter import OpenTelemetryMetricV1Filter

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV1Filter from a JSON string
open_telemetry_metric_v1_filter_instance = OpenTelemetryMetricV1Filter.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV1Filter.to_json())

# convert the object into a dict
open_telemetry_metric_v1_filter_dict = open_telemetry_metric_v1_filter_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Filter from a dict
open_telemetry_metric_v1_filter_from_dict = OpenTelemetryMetricV1Filter.from_dict(open_telemetry_metric_v1_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
