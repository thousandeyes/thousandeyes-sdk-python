# SplunkHecTokenAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  |
**token** | **str** | The HEC token. Returned as *****. Use ***** to retain the current token when updating. |

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_token_authentication import SplunkHecTokenAuthentication

# Replace with a JSON object for SplunkHecTokenAuthentication that includes all required properties
json = "{}"
# create an instance of SplunkHecTokenAuthentication from a JSON string
splunk_hec_token_authentication_instance = SplunkHecTokenAuthentication.from_json(json)
# print the JSON string representation of the object
print(splunk_hec_token_authentication_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
splunk_hec_token_authentication_dict = splunk_hec_token_authentication_instance.to_dict()
# create an instance of SplunkHecTokenAuthentication from a dict
splunk_hec_token_authentication_from_dict = SplunkHecTokenAuthentication.from_dict(splunk_hec_token_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
