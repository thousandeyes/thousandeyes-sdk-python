# TestUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval** | [**TestInterval**](TestInterval.md) |  | [optional] 
**test_name** | **str** | Name of the test. | [optional] 
**protocol** | [**EndpointTestProtocol**](EndpointTestProtocol.md) |  | [optional] 
**is_enabled** | **bool** | Indicates if test is enabled. | [optional] [default to True]
**tcp_probe_mode** | [**TestProbeMode**](TestProbeMode.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_tests.models.test_update import TestUpdate

# Replace with a JSON object for TestUpdate that includes all required properties
json = "{}"
# create an instance of TestUpdate from a JSON string
test_update_instance = TestUpdate.from_json(json)
# print the JSON string representation of the object
print(test_update_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
test_update_dict = test_update_instance.to_dict()
# create an instance of TestUpdate from a dict
test_update_from_dict = TestUpdate.from_dict(test_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


