# OpenTelemetryMetricV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryMetricV2Source]**](OpenTelemetryMetricV2Source.md) | The sources to export. An empty list exports no data. web-rtc and connected-device use account-group scope and are not restricted by selectors. test-result requires at least one test ID or tag ID in either test selector group; local-network requires at least one endpointAgents.tagIds value. Each selected source must meet these requirements, including in mixed-source requests; otherwise, the request returns &#x60;400 Bad Request&#x60;. |
**selectors** | [**OpenTelemetryMetricV2Selectors**](OpenTelemetryMetricV2Selectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_input import OpenTelemetryMetricV2Input

# Replace with a JSON object for OpenTelemetryMetricV2Input that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2Input from a JSON string
open_telemetry_metric_v2_input_instance = OpenTelemetryMetricV2Input.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_input_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v2_input_dict = open_telemetry_metric_v2_input_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Input from a dict
open_telemetry_metric_v2_input_from_dict = OpenTelemetryMetricV2Input.from_dict(open_telemetry_metric_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
