# OpenTelemetryMetricV2AttributesFilter

Attribute names to exclude. An empty list excludes no attributes.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | [**List[V2MetricAttributeFilterName]**](V2MetricAttributeFilterName.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_attributes_filter import OpenTelemetryMetricV2AttributesFilter

# Replace with a JSON object for OpenTelemetryMetricV2AttributesFilter that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2AttributesFilter from a JSON string
open_telemetry_metric_v2_attributes_filter_instance = OpenTelemetryMetricV2AttributesFilter.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_attributes_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v2_attributes_filter_dict = open_telemetry_metric_v2_attributes_filter_instance.to_dict()
# create an instance of OpenTelemetryMetricV2AttributesFilter from a dict
open_telemetry_metric_v2_attributes_filter_from_dict = OpenTelemetryMetricV2AttributesFilter.from_dict(open_telemetry_metric_v2_attributes_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
