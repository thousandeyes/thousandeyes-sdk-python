# OpenTelemetryTraceV2Processors

Optional processing. Omitted/null settings and empty objects configure no corresponding filters, replacing any previous settings on PUT.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryTraceV2Filter**](OpenTelemetryTraceV2Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_v2_processors import OpenTelemetryTraceV2Processors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryTraceV2Processors from a JSON string
open_telemetry_trace_v2_processors_instance = OpenTelemetryTraceV2Processors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryTraceV2Processors.to_json())

# convert the object into a dict
open_telemetry_trace_v2_processors_dict = open_telemetry_trace_v2_processors_instance.to_dict()
# create an instance of OpenTelemetryTraceV2Processors from a dict
open_telemetry_trace_v2_processors_from_dict = OpenTelemetryTraceV2Processors.from_dict(open_telemetry_trace_v2_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
