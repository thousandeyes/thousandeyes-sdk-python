# TestAgentResponseProperties


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source_ip_address** | **str** | IP address of the agent interface used as the source for the test. Returned when a source interface is selected. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.instant_tests.models.test_agent_response_properties import TestAgentResponseProperties

# Replace with a JSON object for TestAgentResponseProperties that includes all required properties
json = "{}"
# create an instance of TestAgentResponseProperties from a JSON string
test_agent_response_properties_instance = TestAgentResponseProperties.from_json(json)
# print the JSON string representation of the object
print(test_agent_response_properties_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
test_agent_response_properties_dict = test_agent_response_properties_instance.to_dict()
# create an instance of TestAgentResponseProperties from a dict
test_agent_response_properties_from_dict = TestAgentResponseProperties.from_dict(test_agent_response_properties_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


