# OpenTelemetryMetricV2Operation

An OpenTelemetry operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique ID of the resource. | [optional] [readonly]
**last_modified_date** | **int** | The date when the resource was last modified (Unix timestamp in milliseconds). | [optional] [readonly]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional] [readonly]
**name** | **str** | The operation name, up to 255 characters after trimming. |
**enabled** | **bool** | Whether the operation is enabled. |
**signal** | **str** | The OpenTelemetry signal. Cannot be changed after creation. |
**data_model_version** | **str** | The data model version. Cannot be changed after creation. |
**type** | [**OpenTelemetryOperationType**](OpenTelemetryOperationType.md) |  | [optional] [readonly]
**input** | [**OpenTelemetryMetricV2Input**](OpenTelemetryMetricV2Input.md) |  |
**processors** | [**OpenTelemetryMetricV2Processors**](OpenTelemetryMetricV2Processors.md) |  | [optional]
**status** | [**OperationStatus**](OperationStatus.md) | The delivery status, independent of whether the operation is enabled. | [optional] [readonly]
**last_success** | **datetime** | The last successful export time, or null if unavailable. | [optional] [readonly]
**last_failure** | **datetime** | The last failed export time, or null if unavailable. | [optional] [readonly]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_metric_v2_operation import OpenTelemetryMetricV2Operation

# Replace with a JSON object for OpenTelemetryMetricV2Operation that includes all required properties
json = "{}"
# create an instance of OpenTelemetryMetricV2Operation from a JSON string
open_telemetry_metric_v2_operation_instance = OpenTelemetryMetricV2Operation.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_metric_v2_operation_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_metric_v2_operation_dict = open_telemetry_metric_v2_operation_instance.to_dict()
# create an instance of OpenTelemetryMetricV2Operation from a dict
open_telemetry_metric_v2_operation_from_dict = OpenTelemetryMetricV2Operation.from_dict(open_telemetry_metric_v2_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
