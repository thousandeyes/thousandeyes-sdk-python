# OpenTelemetryTraceV2Filter

Filters for the selected signal and data model version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes_filter** | [**OpenTelemetryTraceV2AttributeExclusions**](OpenTelemetryTraceV2AttributeExclusions.md) |  | [optional]
**test_types_filter** | [**OpenTelemetryTestTypesFilter**](OpenTelemetryTestTypesFilter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_v2_filter import OpenTelemetryTraceV2Filter

# Replace with a JSON object for OpenTelemetryTraceV2Filter that includes all required properties
json = "{}"
# create an instance of OpenTelemetryTraceV2Filter from a JSON string
open_telemetry_trace_v2_filter_instance = OpenTelemetryTraceV2Filter.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_trace_v2_filter_instance.to_json())

# convert the object into a dict
open_telemetry_trace_v2_filter_dict = open_telemetry_trace_v2_filter_instance.to_dict()
# create an instance of OpenTelemetryTraceV2Filter from a dict
open_telemetry_trace_v2_filter_from_dict = OpenTelemetryTraceV2Filter.from_dict(open_telemetry_trace_v2_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
