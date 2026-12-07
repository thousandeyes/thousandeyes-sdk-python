# OpenTelemetryMetricV2Input

Input configuration. Empty selectors are accepted; a selected source only produces data when its required selectors and other eligibility conditions match.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryMetricV2Source]**](OpenTelemetryMetricV2Source.md) | Complete explicit source selection. Required and nonempty on create and PUT; no default sources are inferred. |
**selectors** | [**OpenTelemetrySelectors**](OpenTelemetrySelectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_input import OpenTelemetryMetricV2Input

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV2Input from a JSON string
open_telemetry_metric_v2_input_instance = OpenTelemetryMetricV2Input.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV2Input.to_json())

# convert the object into a dict
open_telemetry_metric_v2_input_dict = open_telemetry_metric_v2_input_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Input from a dict
open_telemetry_metric_v2_input_from_dict = OpenTelemetryMetricV2Input.from_dict(open_telemetry_metric_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
