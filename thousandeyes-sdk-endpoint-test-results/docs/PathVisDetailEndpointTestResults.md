# PathVisDetailEndpointTestResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[PathVisDetailEndpointTestResult]**](PathVisDetailEndpointTestResult.md) |  | [optional] 
**test** | [**EndpointTest**](EndpointTest.md) | The scheduled test configuration. Omitted when the user lacks the &#x60;View endpoint experience tests&#x60; permission. | [optional] 
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.path_vis_detail_endpoint_test_results import PathVisDetailEndpointTestResults

# Replace with a JSON object for PathVisDetailEndpointTestResults that includes all required properties
json = "{}"
# create an instance of PathVisDetailEndpointTestResults from a JSON string
path_vis_detail_endpoint_test_results_instance = PathVisDetailEndpointTestResults.from_json(json)
# print the JSON string representation of the object
print(path_vis_detail_endpoint_test_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
path_vis_detail_endpoint_test_results_dict = path_vis_detail_endpoint_test_results_instance.to_dict()
# create an instance of PathVisDetailEndpointTestResults from a dict
path_vis_detail_endpoint_test_results_from_dict = PathVisDetailEndpointTestResults.from_dict(path_vis_detail_endpoint_test_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


