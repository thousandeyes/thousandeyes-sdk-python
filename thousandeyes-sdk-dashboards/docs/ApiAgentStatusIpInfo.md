# ApiAgentStatusIpInfo

IP information of the agent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_ip** | **str** | Public IP of the agent. | [optional] 
**private_ip** | **str** | Private IP of the agent. | [optional] 
**ipv6** | **str** |  | [optional] 
**operative_system_version** | **str** |  | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_agent_status_ip_info import ApiAgentStatusIpInfo

# Replace with a JSON object for ApiAgentStatusIpInfo that includes all required properties
json = "{}"
# create an instance of ApiAgentStatusIpInfo from a JSON string
api_agent_status_ip_info_instance = ApiAgentStatusIpInfo.from_json(json)
# print the JSON string representation of the object
print(api_agent_status_ip_info_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_agent_status_ip_info_dict = api_agent_status_ip_info_instance.to_dict()
# create an instance of ApiAgentStatusIpInfo from a dict
api_agent_status_ip_info_from_dict = ApiAgentStatusIpInfo.from_dict(api_agent_status_ip_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


