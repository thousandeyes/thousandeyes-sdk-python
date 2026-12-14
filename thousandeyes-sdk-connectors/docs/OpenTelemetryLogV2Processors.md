# OpenTelemetryLogV2Processors

Processing applied to exported telemetry.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryLogV2Filter**](OpenTelemetryLogV2Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_processors import OpenTelemetryLogV2Processors

# Replace with a JSON object for OpenTelemetryLogV2Processors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryLogV2Processors from a JSON string
open_telemetry_log_v2_processors_instance = OpenTelemetryLogV2Processors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_log_v2_processors_instance.to_json())

# convert the object into a dict
open_telemetry_log_v2_processors_dict = open_telemetry_log_v2_processors_instance.to_dict()
# create an instance of OpenTelemetryLogV2Processors from a dict
open_telemetry_log_v2_processors_from_dict = OpenTelemetryLogV2Processors.from_dict(open_telemetry_log_v2_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
