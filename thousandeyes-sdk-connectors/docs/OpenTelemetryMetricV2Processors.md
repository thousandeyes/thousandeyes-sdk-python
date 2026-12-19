# OpenTelemetryMetricV2Processors

Processing applied to exported telemetry.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryMetricV2Filter**](OpenTelemetryMetricV2Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_processors import OpenTelemetryMetricV2Processors

# Replace with a JSON object for OpenTelemetryMetricV2Processors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2Processors from a JSON string
open_telemetry_metric_v2_processors_instance = OpenTelemetryMetricV2Processors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_processors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v2_processors_dict = open_telemetry_metric_v2_processors_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Processors from a dict
open_telemetry_metric_v2_processors_from_dict = OpenTelemetryMetricV2Processors.from_dict(open_telemetry_metric_v2_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
