# TargetTraceroute


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**destination** | **str** | The target IP address. | [optional] [readonly] 
**error** | **str** | Only present when there is an error | [optional] [readonly] 
**info_flags** | **List[str]** |  | [optional] [readonly] 
**internal_errors** | **List[str]** |  | [optional] [readonly] 
**hops** | [**List[TracerouteHop]**](TracerouteHop.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.target_traceroute import TargetTraceroute

# Replace with a JSON object for TargetTraceroute that includes all required properties
json = "{}"
# create an instance of TargetTraceroute from a JSON string
target_traceroute_instance = TargetTraceroute.from_json(json)
# print the JSON string representation of the object
print(target_traceroute_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
target_traceroute_dict = target_traceroute_instance.to_dict()
# create an instance of TargetTraceroute from a dict
target_traceroute_from_dict = TargetTraceroute.from_dict(target_traceroute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


