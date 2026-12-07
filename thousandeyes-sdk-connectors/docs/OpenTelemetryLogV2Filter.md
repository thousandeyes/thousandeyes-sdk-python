# OpenTelemetryLogV2Filter

Existing filter capabilities for this signal/version. Omitted/null children and lists impose no corresponding restriction. Metric exclusions are supported only for metric Operations.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes_filter** | [**OpenTelemetryLogV2AttributeExclusions**](OpenTelemetryLogV2AttributeExclusions.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_filter import OpenTelemetryLogV2Filter

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryLogV2Filter from a JSON string
open_telemetry_log_v2_filter_instance = OpenTelemetryLogV2Filter.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryLogV2Filter.to_json())

# convert the object into a dict
open_telemetry_log_v2_filter_dict = open_telemetry_log_v2_filter_instance.to_dict()
# create an instance of OpenTelemetryLogV2Filter from a dict
open_telemetry_log_v2_filter_from_dict = OpenTelemetryLogV2Filter.from_dict(open_telemetry_log_v2_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
