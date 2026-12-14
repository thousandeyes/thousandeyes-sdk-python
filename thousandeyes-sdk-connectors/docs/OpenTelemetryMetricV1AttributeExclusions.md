# OpenTelemetryMetricV1AttributeExclusions

Attribute names to exclude. An empty list excludes no attributes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[V1MetricAttributeFilterName]**](V1MetricAttributeFilterName.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_attribute_exclusions import OpenTelemetryMetricV1AttributeExclusions

# Replace with a JSON object for OpenTelemetryMetricV1AttributeExclusions that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV1AttributeExclusions from a JSON string
open_telemetry_metric_v1_attribute_exclusions_instance = OpenTelemetryMetricV1AttributeExclusions.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v1_attribute_exclusions_instance.to_json())

# convert the object into a dict
open_telemetry_metric_v1_attribute_exclusions_dict = open_telemetry_metric_v1_attribute_exclusions_instance.to_dict()
# create an instance of OpenTelemetryMetricV1AttributeExclusions from a dict
open_telemetry_metric_v1_attribute_exclusions_from_dict = OpenTelemetryMetricV1AttributeExclusions.from_dict(open_telemetry_metric_v1_attribute_exclusions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
