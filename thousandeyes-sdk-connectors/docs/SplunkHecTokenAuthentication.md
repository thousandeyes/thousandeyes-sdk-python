# SplunkHecTokenAuthentication


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  |
**token** | **str** | HEC token; returned masked. On same-type update, ***** retains the stored token; a literal replaces it. |

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_token_authentication import SplunkHecTokenAuthentication

# TODO update the JSON string below
json = "{}"
# create an instance of SplunkHecTokenAuthentication from a JSON string
splunk_hec_token_authentication_instance = SplunkHecTokenAuthentication.from_json(json)
# print the JSON string representation of the object
print(SplunkHecTokenAuthentication.to_json())

# convert the object into a dict
splunk_hec_token_authentication_dict = splunk_hec_token_authentication_instance.to_dict()
# create an instance of SplunkHecTokenAuthentication from a dict
splunk_hec_token_authentication_from_dict = SplunkHecTokenAuthentication.from_dict(splunk_hec_token_authentication_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
