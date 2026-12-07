# OpenTelemetryMetricV1Processors

Optional processing. Omitted/null settings and empty objects configure no corresponding filters, replacing any previous settings on PUT.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryMetricV1Filter**](OpenTelemetryMetricV1Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_processors import OpenTelemetryMetricV1Processors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV1Processors from a JSON string
open_telemetry_metric_v1_processors_instance = OpenTelemetryMetricV1Processors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV1Processors.to_json())

# convert the object into a dict
open_telemetry_metric_v1_processors_dict = open_telemetry_metric_v1_processors_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Processors from a dict
open_telemetry_metric_v1_processors_from_dict = OpenTelemetryMetricV1Processors.from_dict(open_telemetry_metric_v1_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
