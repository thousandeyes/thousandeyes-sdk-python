# OpenTelemetryConnector

An OpenTelemetry connector. Supports at most one assigned operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique ID of the resource. | [optional] [readonly]
**last_modified_date** | **int** | The date when the resource was last modified (Unix timestamp in milliseconds). | [optional] [readonly]
**links** | [**OpenTelemetryMetricV1OperationLinks**](OpenTelemetryMetricV1OperationLinks.md) |  | [optional]
**type** | [**OpenTelemetryConnectorType**](OpenTelemetryConnectorType.md) |  |
**name** | **str** |  |
**target** | **str** | The HTTPS ingestion URL. HTTP uses the complete URL without appending a path. gRPC requires a host and optional port, with no path. |
**transport** | [**OpenTelemetryTransport**](OpenTelemetryTransport.md) |  |
**authentication** | [**OpenTelemetryConnectorAuthentication**](OpenTelemetryConnectorAuthentication.md) |  | [optional]
**headers** | [**List[OpenTelemetryConnectorHeader]**](OpenTelemetryConnectorHeader.md) | Custom headers. Repeated names use separate entries; currently only the last value per case-insensitive name is sent. | [optional]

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
