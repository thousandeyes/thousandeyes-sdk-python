# ApiAgentLocation

Location of the agent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**latitude** | **float** | Latitude of the agent. | [optional] 
**longitude** | **float** | Longitude of the agent. | [optional] 
**location_name** | **str** | Name of the agent location. | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_agent_location import ApiAgentLocation

# Replace with a JSON object for ApiAgentLocation that includes all required properties
json = "{}"
# create an instance of ApiAgentLocation from a JSON string
api_agent_location_instance = ApiAgentLocation.from_json(json)
# print the JSON string representation of the object
print(api_agent_location_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_agent_location_dict = api_agent_location_instance.to_dict()
# create an instance of ApiAgentLocation from a dict
api_agent_location_from_dict = ApiAgentLocation.from_dict(api_agent_location_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


