# OpenTelemetryMetricV2Selectors

Selectors for the selected sources. Omitted, null or empty groups and ID lists select no resources. Nonempty selectors must apply to a selected source.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**network_app_synthetics_tests** | [**OpenTelemetryTestSelectors**](OpenTelemetryTestSelectors.md) |  | [optional]
**endpoint_experience_tests** | [**OpenTelemetryTestSelectors**](OpenTelemetryTestSelectors.md) |  | [optional]
**endpoint_agents** | [**OpenTelemetryEndpointAgentSelectors**](OpenTelemetryEndpointAgentSelectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_selectors import OpenTelemetryMetricV2Selectors

# Replace with a JSON object for OpenTelemetryMetricV2Selectors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2Selectors from a JSON string
open_telemetry_metric_v2_selectors_instance = OpenTelemetryMetricV2Selectors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_selectors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v2_selectors_dict = open_telemetry_metric_v2_selectors_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Selectors from a dict
open_telemetry_metric_v2_selectors_from_dict = OpenTelemetryMetricV2Selectors.from_dict(open_telemetry_metric_v2_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
