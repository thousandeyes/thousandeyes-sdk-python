# OpenTelemetryLogV2Filter

Filters for the selected signal and data model version.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**attributes_filter** | [**OpenTelemetryLogV2AttributeExclusions**](OpenTelemetryLogV2AttributeExclusions.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_filter import OpenTelemetryLogV2Filter

# Replace with a JSON object for OpenTelemetryLogV2Filter that includes all required properties
json = "{}"
# create an instance of OpenTelemetryLogV2Filter from a JSON string
open_telemetry_log_v2_filter_instance = OpenTelemetryLogV2Filter.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_log_v2_filter_instance.to_json())

# convert the object into a dict
open_telemetry_log_v2_filter_dict = open_telemetry_log_v2_filter_instance.to_dict()
# create an instance of OpenTelemetryLogV2Filter from a dict
open_telemetry_log_v2_filter_from_dict = OpenTelemetryLogV2Filter.from_dict(open_telemetry_log_v2_filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
