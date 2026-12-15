# EndpointHttpDataPointScore


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_score** | **float** | A fine-grained score between 0 and 100. | [optional] 
**quality** | [**ApplicationScoreQuality**](ApplicationScoreQuality.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_http_data_point_score import EndpointHttpDataPointScore

# Replace with a JSON object for EndpointHttpDataPointScore that includes all required properties
json = "{}"
# create an instance of EndpointHttpDataPointScore from a JSON string
endpoint_http_data_point_score_instance = EndpointHttpDataPointScore.from_json(json)
# print the JSON string representation of the object
print(endpoint_http_data_point_score_instance.to_json())

# convert the object to a JSON-compatible dict, including read-only and null-valued fields
# pass include_read_only=False to omit read-only fields or mode="python" to keep Python objects
endpoint_http_data_point_score_dict = endpoint_http_data_point_score_instance.to_dict()
# create an instance of EndpointHttpDataPointScore from a dict
endpoint_http_data_point_score_from_dict = EndpointHttpDataPointScore.from_dict(endpoint_http_data_point_score_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


