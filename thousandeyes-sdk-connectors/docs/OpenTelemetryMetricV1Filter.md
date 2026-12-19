# OpenTelemetryMetricV1Filter

Filters for the selected signal and data model version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes** | [**OpenTelemetryMetricV1AttributesFilter**](OpenTelemetryMetricV1AttributesFilter.md) |  | [optional]
**test_types** | [**OpenTelemetryTestTypesFilter**](OpenTelemetryTestTypesFilter.md) |  | [optional]
**metrics** | [**OpenTelemetryMetricV1MetricsFilter**](OpenTelemetryMetricV1MetricsFilter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_filter import OpenTelemetryMetricV1Filter

# Replace with a JSON object for OpenTelemetryMetricV1Filter that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV1Filter from a JSON string
open_telemetry_metric_v1_filter_instance = OpenTelemetryMetricV1Filter.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v1_filter_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v1_filter_dict = open_telemetry_metric_v1_filter_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Filter from a dict
open_telemetry_metric_v1_filter_from_dict = OpenTelemetryMetricV1Filter.from_dict(open_telemetry_metric_v1_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
