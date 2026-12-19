# InternetInsightsApiAffectedTest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 

## Example

```python
from thousandeyes_sdk.internet_insights.models.internet_insights_api_affected_test import InternetInsightsApiAffectedTest

# Replace with a JSON object for InternetInsightsApiAffectedTest that includes all required properties
json = "{}"
# create an instance of InternetInsightsApiAffectedTest from a JSON string
internet_insights_api_affected_test_instance = InternetInsightsApiAffectedTest.from_json(json)
# print the JSON string representation of the object
print(internet_insights_api_affected_test_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
internet_insights_api_affected_test_dict = internet_insights_api_affected_test_instance.to_dict()
# create an instance of InternetInsightsApiAffectedTest from a dict
internet_insights_api_affected_test_from_dict = InternetInsightsApiAffectedTest.from_dict(internet_insights_api_affected_test_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


