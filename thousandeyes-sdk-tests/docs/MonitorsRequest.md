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

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
monitors_request_dict = monitors_request_instance.to_dict()
# create an instance of MonitorsRequest from a dict
monitors_request_from_dict = MonitorsRequest.from_dict(monitors_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


