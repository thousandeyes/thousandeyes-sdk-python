# UnexpandedTest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**interval** | [**TestInterval**](TestInterval.md) |  | [optional] 
**alerts_enabled** | **bool** | Indicates if alerts are enabled. | [optional] 
**enabled** | **bool** | Test is enabled. | [optional] [default to True]

## Example

```python
from thousandeyes_sdk.snapshots.models.unexpanded_test import UnexpandedTest

# Replace with a JSON object for UnexpandedTest that includes all required properties
json = "{}"
# create an instance of UnexpandedTest from a JSON string
unexpanded_test_instance = UnexpandedTest.from_json(json)
# print the JSON string representation of the object
print(unexpanded_test_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
unexpanded_test_dict = unexpanded_test_instance.to_dict()
# create an instance of UnexpandedTest from a dict
unexpanded_test_from_dict = UnexpandedTest.from_dict(unexpanded_test_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


