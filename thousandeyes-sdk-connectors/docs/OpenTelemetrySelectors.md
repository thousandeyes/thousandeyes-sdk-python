# OpenTelemetrySelectors

Optional grouped selections. test-result uses either/both test domains; har and netpath use networkAppSyntheticsTests; local-network uses endpointAgents. Nonempty selectors that apply to none of input.sources return 400. Empty selections are accepted and can produce no data. Omitted/null groups and lists are empty, including omitted siblings in supplied objects.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**network_app_synthetics_tests** | [**OpenTelemetryTestSelectors**](OpenTelemetryTestSelectors.md) |  | [optional]
**endpoint_experience_tests** | [**OpenTelemetryTestSelectors**](OpenTelemetryTestSelectors.md) |  | [optional]
**endpoint_agents** | [**OpenTelemetryEndpointAgentSelectors**](OpenTelemetryEndpointAgentSelectors.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_selectors import OpenTelemetrySelectors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetrySelectors from a JSON string
open_telemetry_selectors_instance = OpenTelemetrySelectors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetrySelectors.to_json())

# convert the object into a dict
open_telemetry_selectors_dict = open_telemetry_selectors_instance.to_dict()
# create an instance of OpenTelemetrySelectors from a dict
open_telemetry_selectors_from_dict = OpenTelemetrySelectors.from_dict(open_telemetry_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
