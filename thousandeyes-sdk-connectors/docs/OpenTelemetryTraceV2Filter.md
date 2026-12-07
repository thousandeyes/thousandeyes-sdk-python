# OpenTelemetryTraceV2Filter

Existing filter capabilities for this signal/version. Omitted/null children and lists impose no corresponding restriction. Metric exclusions are supported only for metric Operations.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes_filter** | [**OpenTelemetryTraceV2AttributeExclusions**](OpenTelemetryTraceV2AttributeExclusions.md) |  | [optional]
**test_types_filter** | [**OpenTelemetryTestTypesFilter**](OpenTelemetryTestTypesFilter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_v2_filter import OpenTelemetryTraceV2Filter

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryTraceV2Filter from a JSON string
open_telemetry_trace_v2_filter_instance = OpenTelemetryTraceV2Filter.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryTraceV2Filter.to_json())

# convert the object into a dict
open_telemetry_trace_v2_filter_dict = open_telemetry_trace_v2_filter_instance.to_dict()
# create an instance of OpenTelemetryTraceV2Filter from a dict
open_telemetry_trace_v2_filter_from_dict = OpenTelemetryTraceV2Filter.from_dict(open_telemetry_trace_v2_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
