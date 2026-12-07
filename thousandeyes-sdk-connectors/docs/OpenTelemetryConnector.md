# OpenTelemetryConnector

OTLP destination. May exist without an Operation and may be associated with at most one Operation. PUT follows existing public Connector replacement, validation and masked-secret rules. With unchanged authentication type, exact ***** masks retain corresponding stored secrets; literal values replace them. Omission does not universally preserve credentials, and changing methods does not carry secrets across methods. Deletion removes this Connector and its association, leaving the Operation and its enabled intent intact.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Server-assigned resource ID. Input values are ignored. | [optional] [readonly]
**last_modified_date** | **int** | Last modification time as a Unix timestamp in milliseconds. | [optional] [readonly]
**links** | [**OpenTelemetryMetricV1OperationLinks**](OpenTelemetryMetricV1OperationLinks.md) |  | [optional]
**type** | [**OpenTelemetryConnectorType**](OpenTelemetryConnectorType.md) |  |
**name** | **str** |  |
**target** | **str** | HTTP: exact final HTTPS ingestion URL, including any required path; signal-specific paths are not appended. gRPC: HTTPS host and optional port with no path. Existing URL validation also applies. |
**transport** | [**OpenTelemetryTransport**](OpenTelemetryTransport.md) |  |
**authentication** | [**OpenTelemetryConnectorAuthentication**](OpenTelemetryConnectorAuthentication.md) |  | [optional]
**headers** | [**List[OpenTelemetryConnectorHeader]**](OpenTelemetryConnectorHeader.md) | Optional custom headers. Represent repeated names as separate entries. Current release limitation: only the last value per case-insensitive name is forwarded. Custom Authorization takes precedence over configured authentication. Header values are masked on read. | [optional]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_connector import OpenTelemetryConnector

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryConnector from a JSON string
open_telemetry_connector_instance = OpenTelemetryConnector.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryConnector.to_json())

# convert the object into a dict
open_telemetry_connector_dict = open_telemetry_connector_instance.to_dict()
# create an instance of OpenTelemetryConnector from a dict
open_telemetry_connector_from_dict = OpenTelemetryConnector.from_dict(open_telemetry_connector_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
