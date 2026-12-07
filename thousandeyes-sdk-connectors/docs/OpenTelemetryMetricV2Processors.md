# OpenTelemetryMetricV2Processors

Optional processing. Omitted/null settings and empty objects configure no corresponding filters, replacing any previous settings on PUT.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryMetricV2Filter**](OpenTelemetryMetricV2Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_processors import OpenTelemetryMetricV2Processors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV2Processors from a JSON string
open_telemetry_metric_v2_processors_instance = OpenTelemetryMetricV2Processors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV2Processors.to_json())

# convert the object into a dict
open_telemetry_metric_v2_processors_dict = open_telemetry_metric_v2_processors_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Processors from a dict
open_telemetry_metric_v2_processors_from_dict = OpenTelemetryMetricV2Processors.from_dict(open_telemetry_metric_v2_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
