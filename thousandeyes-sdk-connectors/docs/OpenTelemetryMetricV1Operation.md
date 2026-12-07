# OpenTelemetryMetricV1Operation

OpenTelemetry Operation configuration and read-only state. Create and PUT require name, enabled, signal, dataModelVersion and input.sources. PUT fully replaces writable configuration; omitted/null optional settings reset as on create. Unknown and read-only request properties are ignored recursively. On PUT, signal and dataModelVersion must match the existing resource or the request returns 400. Changing either requires a new Operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | Server-assigned resource ID. Input values are ignored. | [optional] [readonly]
**last_modified_date** | **int** | Last modification time as a Unix timestamp in milliseconds. | [optional] [readonly]
**links** | [**OpenTelemetryMetricV1OperationLinks**](OpenTelemetryMetricV1OperationLinks.md) |  | [optional]
**name** | **str** | Operation name. Must contain non-whitespace characters and be at most 255 characters after trimming; existing account-scoped uniqueness rules apply. |
**enabled** | **bool** | Configured enabled intent, independent of status. An unassociated Operation can remain enabled but does not deliver data. Assignment changes do not change this value. |
**signal** | **str** | OpenTelemetry signal. Fixed at creation. |
**data_model_version** | **str** | Data model version fixed at creation; not a concurrency revision. |
**type** | [**OpenTelemetryOperationType**](OpenTelemetryOperationType.md) |  | [optional]
**input** | [**OpenTelemetryMetricV1Input**](OpenTelemetryMetricV1Input.md) |  |
**processors** | [**OpenTelemetryMetricV1Processors**](OpenTelemetryMetricV1Processors.md) |  | [optional]
**status** | [**OperationStatus**](OperationStatus.md) | Last-reported delivery/connectivity status. Independent of enabled intent and not an instantaneous delivery guarantee. | [optional] [readonly]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v1_operation import OpenTelemetryMetricV1Operation

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryMetricV1Operation from a JSON string
open_telemetry_metric_v1_operation_instance = OpenTelemetryMetricV1Operation.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryMetricV1Operation.to_json())

# convert the object into a dict
open_telemetry_metric_v1_operation_dict = open_telemetry_metric_v1_operation_instance.to_dict()
# create an instance of OpenTelemetryMetricV1Operation from a dict
open_telemetry_metric_v1_operation_from_dict = OpenTelemetryMetricV1Operation.from_dict(open_telemetry_metric_v1_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
