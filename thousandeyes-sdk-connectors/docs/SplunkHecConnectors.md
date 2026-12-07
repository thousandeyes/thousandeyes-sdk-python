# SplunkHecConnectors

Splunk HEC Connectors in the selected account group.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[SplunkHecConnector]**](SplunkHecConnector.md) |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_connectors import SplunkHecConnectors

# TODO update the JSON string below
json = "{}"
# create an instance of SplunkHecConnectors from a JSON string
splunk_hec_connectors_instance = SplunkHecConnectors.from_json(json)
# print the JSON string representation of the object
print(SplunkHecConnectors.to_json())

# convert the object into a dict
splunk_hec_connectors_dict = splunk_hec_connectors_instance.to_dict()
# create an instance of SplunkHecConnectors from a dict
splunk_hec_connectors_from_dict = SplunkHecConnectors.from_dict(splunk_hec_connectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
