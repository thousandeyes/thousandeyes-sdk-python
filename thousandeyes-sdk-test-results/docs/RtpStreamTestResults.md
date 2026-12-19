# RtpStreamTestResults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**results** | [**List[RtpStreamTestResult]**](RtpStreamTestResult.md) |  | [optional] 
**test** | [**SimpleTest**](SimpleTest.md) |  | [optional] 
**start_date** | **datetime** | (Optional) When passing &#x60;window&#x60; or &#x60;startDate&#x60; parameter,  the client will also receive the &#x60;startDate&#x60; field indicating the UTC start date of the data&#39;s time range being retrieved  (ISO date-time format). | [optional] [readonly] 
**end_date** | **datetime** | (Optional) When passing &#x60;window&#x60; or &#x60;endDate&#x60; parameter,  the client will also receive the &#x60;endDate&#x60; field indicating the UTC end date of the data&#39;s time range being retrieved  (ISO date-time format). | [optional] [readonly] 
**links** | [**PaginationLinks**](PaginationLinks.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.test_results.models.rtp_stream_test_results import RtpStreamTestResults

# Replace with a JSON object for RtpStreamTestResults that includes all required properties
json = "{}"
# create an instance of RtpStreamTestResults from a JSON string
rtp_stream_test_results_instance = RtpStreamTestResults.from_json(json)
# print the JSON string representation of the object
print(rtp_stream_test_results_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
rtp_stream_test_results_dict = rtp_stream_test_results_instance.to_dict()
# create an instance of RtpStreamTestResults from a dict
rtp_stream_test_results_from_dict = RtpStreamTestResults.from_dict(rtp_stream_test_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


