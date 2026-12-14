# OpenTelemetryLogOperation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The unique ID of the resource. | [optional] [readonly]
**last_modified_date** | **int** | The date when the resource was last modified (Unix timestamp in milliseconds). | [optional] [readonly]
**links** | [**SelfLinks**](SelfLinks.md) |  | [optional]
**name** | **str** | The operation name, up to 255 characters after trimming. |
**enabled** | **bool** | Whether the operation is enabled. |
**signal** | **str** | The OpenTelemetry signal. Cannot be changed after creation. |
**data_model_version** | **str** | The data model version. Cannot be changed after creation. |
**type** | [**OpenTelemetryOperationType**](OpenTelemetryOperationType.md) |  | [optional]
**input** | [**OpenTelemetryLogV2Input**](OpenTelemetryLogV2Input.md) |  |
**processors** | [**OpenTelemetryLogV2Processors**](OpenTelemetryLogV2Processors.md) |  | [optional]
**status** | [**OperationStatus**](OperationStatus.md) | The delivery status, independent of whether the operation is enabled. | [optional] [readonly]
**last_success** | **datetime** | The last successful export time, or null if unavailable. | [optional] [readonly]
**last_failure** | **datetime** | The last failed export time, or null if unavailable. | [optional] [readonly]

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_operation import OpenTelemetryLogOperation

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryLogOperation from a JSON string
open_telemetry_log_operation_instance = OpenTelemetryLogOperation.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryLogOperation.to_json())

# convert the object into a dict
open_telemetry_log_operation_dict = open_telemetry_log_operation_instance.to_dict()
# create an instance of OpenTelemetryLogOperation from a dict
open_telemetry_log_operation_from_dict = OpenTelemetryLogOperation.from_dict(open_telemetry_log_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
