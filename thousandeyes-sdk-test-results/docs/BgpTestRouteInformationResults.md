# BgpTestRouteInformationResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[BgpTestRouteInformationResult]**](BgpTestRouteInformationResult.md) |  | [optional] 
**test** | [**SimpleTest**](SimpleTest.md) |  | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.bgp_test_route_information_results import BgpTestRouteInformationResults

# Replace with a JSON object for BgpTestRouteInformationResults that includes all required properties
json = "{}"
# create an instance of BgpTestRouteInformationResults from a JSON string
bgp_test_route_information_results_instance = BgpTestRouteInformationResults.from_json(json)
# print the JSON string representation of the object
print(bgp_test_route_information_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
bgp_test_route_information_results_dict = bgp_test_route_information_results_instance.to_dict()
# create an instance of BgpTestRouteInformationResults from a dict
bgp_test_route_information_results_from_dict = BgpTestRouteInformationResults.from_dict(bgp_test_route_information_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


