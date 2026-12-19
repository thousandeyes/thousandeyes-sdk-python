# SplunkHecConnector

A Splunk HEC connector. Supports at most one assigned operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique ID of the resource. | [optional] [readonly]
**last_modified_date** | **int** | The date when the resource was last modified (Unix timestamp in milliseconds). | [optional] [readonly]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] [readonly]
**type** | [**SplunkHecConnectorType**](SplunkHecConnectorType.md) |  |
**name** | **str** |  |
**target** | **str** | The HTTPS HEC ingestion URL. |
**authentication** | [**SplunkHecTokenAuthentication**](SplunkHecTokenAuthentication.md) |  |
**source** | **str** | The event source. Defaults to ThousandEyesOTel. | [optional]
**source_type** | **str** | The event source type. Defaults to ThousandEyesOTel. | [optional]
**index** | **str** | The destination index. | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_connector import SplunkHecConnector

# Replace with a JSON object for SplunkHecConnector that includes all required properties
json = "{}"
# create an instance of SplunkHecConnector from a JSON string
splunk_hec_connector_instance = SplunkHecConnector.from_json(json)
# print the JSON string representation of the object
print(splunk_hec_connector_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
splunk_hec_connector_dict = splunk_hec_connector_instance.to_dict()
# create an instance of SplunkHecConnector from a dict
splunk_hec_connector_from_dict = SplunkHecConnector.from_dict(splunk_hec_connector_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
