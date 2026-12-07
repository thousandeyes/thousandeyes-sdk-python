# OpenTelemetryEndpointAgentSelectors

Endpoint-agent tags for local-network data. Empty selections select no agents.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag_ids** | **List[str]** |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_endpoint_agent_selectors import OpenTelemetryEndpointAgentSelectors

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryEndpointAgentSelectors from a JSON string
open_telemetry_endpoint_agent_selectors_instance = OpenTelemetryEndpointAgentSelectors.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryEndpointAgentSelectors.to_json())

# convert the object into a dict
open_telemetry_endpoint_agent_selectors_dict = open_telemetry_endpoint_agent_selectors_instance.to_dict()
# create an instance of OpenTelemetryEndpointAgentSelectors from a dict
open_telemetry_endpoint_agent_selectors_from_dict = OpenTelemetryEndpointAgentSelectors.from_dict(open_telemetry_endpoint_agent_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
