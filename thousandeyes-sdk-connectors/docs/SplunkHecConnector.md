# SplunkHecConnector

Splunk HEC destination for an independent OpenTelemetry Operation. At most one Operation may be associated. Existing public Connector replacement, validation and masked-token update semantics apply. Deletion removes only this Connector and the association, leaving the Operation intact.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Server-assigned resource ID. Input values are ignored. | [optional] [readonly]
**last_modified_date** | **int** | Last modification time as a Unix timestamp in milliseconds. | [optional] [readonly]
**links** | [**OpenTelemetryMetricV1OperationLinks**](OpenTelemetryMetricV1OperationLinks.md) |  | [optional]
**type** | [**SplunkHecConnectorType**](SplunkHecConnectorType.md) |  |
**name** | **str** |  |
**target** | **str** | Final HTTPS HEC ingestion endpoint, subject to existing Connector URL validation. |
**authentication** | [**SplunkHecTokenAuthentication**](SplunkHecTokenAuthentication.md) |  |
**source** | **str** | Optional source override. Effective default when omitted on create is ThousandEyesOTel. | [optional]
**source_type** | **str** | Optional source type override. Effective default when omitted on create is ThousandEyesOTel. | [optional]
**index** | **str** | Optional index override. Omission on create supplies no explicit index override. | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.splunk_hec_connector import SplunkHecConnector

# TODO update the JSON string below
json = "{}"
# create an instance of SplunkHecConnector from a JSON string
splunk_hec_connector_instance = SplunkHecConnector.from_json(json)
# print the JSON string representation of the object
print(SplunkHecConnector.to_json())

# convert the object into a dict
splunk_hec_connector_dict = splunk_hec_connector_instance.to_dict()
# create an instance of SplunkHecConnector from a dict
splunk_hec_connector_from_dict = SplunkHecConnector.from_dict(splunk_hec_connector_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
