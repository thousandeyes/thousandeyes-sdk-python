# OpenTelemetryEndpointAgentSelectors

Selects endpoint agents by tag for local-network data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tag_ids** | **List[str]** |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_endpoint_agent_selectors import OpenTelemetryEndpointAgentSelectors

# Replace with a JSON object for OpenTelemetryEndpointAgentSelectors that includes all required properties
json = "{}"
# create an instance of OpenTelemetryEndpointAgentSelectors from a JSON string
open_telemetry_endpoint_agent_selectors_instance = OpenTelemetryEndpointAgentSelectors.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_endpoint_agent_selectors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_endpoint_agent_selectors_dict = open_telemetry_endpoint_agent_selectors_instance.to_dict()
# create an instance of OpenTelemetryEndpointAgentSelectors from a dict
open_telemetry_endpoint_agent_selectors_from_dict = OpenTelemetryEndpointAgentSelectors.from_dict(open_telemetry_endpoint_agent_selectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
