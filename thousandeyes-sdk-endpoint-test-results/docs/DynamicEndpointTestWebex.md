# DynamicEndpointTestWebex

Contains object with webex information. Only returned for webex applications.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conference_id** | **str** | Webex conference ID. | [optional] [readonly] 
**correlation_id** | **str** | Webex conference correlation ID. | [optional] [readonly] 
**local_sip_session_id** | **str** | Webex calling local sip session ID. | [optional] [readonly] 
**meeting_app** | **str** | RoomOS meeting app. | [optional] [readonly] 
**remote_sip_session_id** | **str** | Webex calling remote sip session ID. | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.dynamic_endpoint_test_webex import DynamicEndpointTestWebex

# Replace with a JSON object for DynamicEndpointTestWebex that includes all required properties
json = "{}"
# create an instance of DynamicEndpointTestWebex from a JSON string
dynamic_endpoint_test_webex_instance = DynamicEndpointTestWebex.from_json(json)
# print the JSON string representation of the object
print(dynamic_endpoint_test_webex_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dynamic_endpoint_test_webex_dict = dynamic_endpoint_test_webex_instance.to_dict()
# create an instance of DynamicEndpointTestWebex from a dict
dynamic_endpoint_test_webex_from_dict = DynamicEndpointTestWebex.from_dict(dynamic_endpoint_test_webex_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


