# DnsServerTestResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **datetime** | Data point date UTC (ISO date-time format). | [optional] [readonly] 
**round_id** | **int** | Epoch time (seconds) indicating the start time of the round | [optional] [readonly] 
**links** | [**TestResultAppLinks**](TestResultAppLinks.md) |  | [optional] 
**start_time** | **int** | Epoch time (seconds) indicating the start time of the round | [optional] [readonly] 
**end_time** | **int** | Epoch time (seconds) indicating the end time of the round | [optional] [readonly] 
**agent** | [**TestResultAgent**](TestResultAgent.md) |  | [optional] 
**server_id** | **str** | Internal ID of DNS server being tested | [optional] [readonly] 
**server** | **str** | Canonical name of server being tested | [optional] [readonly] 
**resolution_time** | **int** | How long it took to run the query against the serverow long it took to run the query against the server | [optional] [readonly] 
**error_details** | **str** | Error details, if an error were encountered | [optional] [readonly] 
**mappings** | **str** | Final mappings returned from the request | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.test_results.models.dns_server_test_result import DnsServerTestResult

# Replace with a JSON object for DnsServerTestResult that includes all required properties
json = "{}"
# create an instance of DnsServerTestResult from a JSON string
dns_server_test_result_instance = DnsServerTestResult.from_json(json)
# print the JSON string representation of the object
print(dns_server_test_result_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
dns_server_test_result_dict = dns_server_test_result_instance.to_dict()
# create an instance of DnsServerTestResult from a dict
dns_server_test_result_from_dict = DnsServerTestResult.from_dict(dns_server_test_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


