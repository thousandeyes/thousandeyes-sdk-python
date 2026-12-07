# OpenTelemetryLogV2Processors

Optional processing. Omitted/null settings and empty objects configure no corresponding filters, replacing any previous settings on PUT.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**filter** | [**OpenTelemetryLogV2Filter**](OpenTelemetryLogV2Filter.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_processors import OpenTelemetryLogV2Processors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryLogV2Processors from a JSON string
open_telemetry_log_v2_processors_instance = OpenTelemetryLogV2Processors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryLogV2Processors.to_json())

# convert the object into a dict
open_telemetry_log_v2_processors_dict = open_telemetry_log_v2_processors_instance.to_dict()
# create an instance of OpenTelemetryLogV2Processors from a dict
open_telemetry_log_v2_processors_from_dict = OpenTelemetryLogV2Processors.from_dict(open_telemetry_log_v2_processors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
