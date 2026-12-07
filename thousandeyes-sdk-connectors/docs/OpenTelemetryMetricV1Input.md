# OpenTelemetryMetricV1Input

Input configuration. Empty selectors are accepted; a selected source only produces data when its required selectors and other eligibility conditions match.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryMetricV1Source]**](OpenTelemetryMetricV1Source.md) | Complete explicit source selection. Required and nonempty on create and PUT; no default sources are inferred. |
**selectors** | [**OpenTelemetrySelectors**](OpenTelemetrySelectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_input import OpenTelemetryMetricV1Input

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV1Input from a JSON string
open_telemetry_metric_v1_input_instance = OpenTelemetryMetricV1Input.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV1Input.to_json())

# convert the object into a dict
open_telemetry_metric_v1_input_dict = open_telemetry_metric_v1_input_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Input from a dict
open_telemetry_metric_v1_input_from_dict = OpenTelemetryMetricV1Input.from_dict(open_telemetry_metric_v1_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
