# MonitorsRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**monitors** | **List[str]** | Contains list of BGP monitor IDs (get &#x60;monitorId&#x60; from &#x60;/monitors&#x60; endpoint) | [optional] 

## Example

```python
from thousandeyes_sdk.tests.models.monitors_request import MonitorsRequest

# Replace with a JSON object for MonitorsRequest that includes all required properties
json = "{}"
# create an instance of MonitorsRequest from a JSON string
monitors_request_instance = MonitorsRequest.from_json(json)
# print the JSON string representation of the object
print(monitors_request_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
monitors_request_dict = monitors_request_instance.to_dict()
# create an instance of MonitorsRequest from a dict
monitors_request_from_dict = MonitorsRequest.from_dict(monitors_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


