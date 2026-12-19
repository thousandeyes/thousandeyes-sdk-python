# ApiAgentStatusSummary

Summary of the agent status.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**online** | **int** | Shows the number of agents with an online status. | [optional] 
**offline** | **int** | Shows the number of agents with an offline status. | [optional] 
**disabled** | **int** | Shows the number of agents with disabled status. | [optional] 

## Example

```python
from thousandeyes_sdk.dashboards.models.api_agent_status_summary import ApiAgentStatusSummary

# Replace with a JSON object for ApiAgentStatusSummary that includes all required properties
json = "{}"
# create an instance of ApiAgentStatusSummary from a JSON string
api_agent_status_summary_instance = ApiAgentStatusSummary.from_json(json)
# print the JSON string representation of the object
print(api_agent_status_summary_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_agent_status_summary_dict = api_agent_status_summary_instance.to_dict()
# create an instance of ApiAgentStatusSummary from a dict
api_agent_status_summary_from_dict = ApiAgentStatusSummary.from_dict(api_agent_status_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


