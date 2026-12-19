# OpenTelemetryMetricV1Processors

Processing applied to exported telemetry.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryMetricV1Filter**](OpenTelemetryMetricV1Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_processors import OpenTelemetryMetricV1Processors

# Replace with a JSON object for OpenTelemetryMetricV1Processors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV1Processors from a JSON string
open_telemetry_metric_v1_processors_instance = OpenTelemetryMetricV1Processors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v1_processors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v1_processors_dict = open_telemetry_metric_v1_processors_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Processors from a dict
open_telemetry_metric_v1_processors_from_dict = OpenTelemetryMetricV1Processors.from_dict(open_telemetry_metric_v1_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
