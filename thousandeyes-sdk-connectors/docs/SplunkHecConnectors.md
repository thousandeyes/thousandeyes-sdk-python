# SplunkHecConnectors

A list of Splunk HEC connectors.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[SplunkHecConnector]**](SplunkHecConnector.md) |  | [optional]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_connectors import SplunkHecConnectors

# Replace with a JSON object for SplunkHecConnectors that includes all required properties
json = "{}"
# create an instance of SplunkHecConnectors from a JSON string
splunk_hec_connectors_instance = SplunkHecConnectors.from_json(json)
# print the JSON string representation of the object
print(splunk_hec_connectors_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
splunk_hec_connectors_dict = splunk_hec_connectors_instance.to_dict()
# create an instance of SplunkHecConnectors from a dict
splunk_hec_connectors_from_dict = SplunkHecConnectors.from_dict(splunk_hec_connectors_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
