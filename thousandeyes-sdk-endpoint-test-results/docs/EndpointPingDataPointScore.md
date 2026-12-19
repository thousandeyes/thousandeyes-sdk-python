# EndpointPingDataPointScore


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_score** | **float** | A fine-grained score between 0 and 100. | [optional] 
**quality** | [**ApplicationScoreQuality**](ApplicationScoreQuality.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_ping_data_point_score import EndpointPingDataPointScore

# Replace with a JSON object for EndpointPingDataPointScore that includes all required properties
json = "{}"
# create an instance of EndpointPingDataPointScore from a JSON string
endpoint_ping_data_point_score_instance = EndpointPingDataPointScore.from_json(json)
# print the JSON string representation of the object
print(endpoint_ping_data_point_score_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_ping_data_point_score_dict = endpoint_ping_data_point_score_instance.to_dict()
# create an instance of EndpointPingDataPointScore from a dict
endpoint_ping_data_point_score_from_dict = EndpointPingDataPointScore.from_dict(endpoint_ping_data_point_score_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


