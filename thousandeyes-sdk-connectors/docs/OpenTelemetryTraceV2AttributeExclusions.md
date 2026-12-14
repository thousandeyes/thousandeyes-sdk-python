# OpenTelemetryTraceV2AttributeExclusions

Attribute names to exclude. An empty list excludes no attributes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[V2TraceAttributeFilterName]**](V2TraceAttributeFilterName.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_trace_v2_attribute_exclusions import OpenTelemetryTraceV2AttributeExclusions

# Replace with a JSON object for OpenTelemetryTraceV2AttributeExclusions that includes all required properties
json = "{}"
# create an instance of OpenTelemetryTraceV2AttributeExclusions from a JSON string
open_telemetry_trace_v2_attribute_exclusions_instance = OpenTelemetryTraceV2AttributeExclusions.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_trace_v2_attribute_exclusions_instance.to_json())

# convert the object into a dict
open_telemetry_trace_v2_attribute_exclusions_dict = open_telemetry_trace_v2_attribute_exclusions_instance.to_dict()
# create an instance of OpenTelemetryTraceV2AttributeExclusions from a dict
open_telemetry_trace_v2_attribute_exclusions_from_dict = OpenTelemetryTraceV2AttributeExclusions.from_dict(open_telemetry_trace_v2_attribute_exclusions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
