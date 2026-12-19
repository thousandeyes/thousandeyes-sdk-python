# OpenTelemetryLogV2Input

The sources and selectors for the operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sources** | [**List[OpenTelemetryLogV2Source]**](OpenTelemetryLogV2Source.md) | The sources to export. Must contain only activity-log. activity-log uses account-group scope and does not use selectors. Exporting &#x60;activity-log&#x60; requires the *View activity log for all users in account group* permission (&#x60;AUDIT_USER_EVENTS_READ_ALL_USERS_IN_ACCOUNT&#x60;). |

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_log_v2_input import OpenTelemetryLogV2Input

# Replace with a JSON object for OpenTelemetryLogV2Input that includes all required properties
json = "{}"
# create an instance of OpenTelemetryLogV2Input from a JSON string
open_telemetry_log_v2_input_instance = OpenTelemetryLogV2Input.from_json(json)
# print the JSON string representation of the object
print(open_telemetry_log_v2_input_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
open_telemetry_log_v2_input_dict = open_telemetry_log_v2_input_instance.to_dict()
# create an instance of OpenTelemetryLogV2Input from a dict
open_telemetry_log_v2_input_from_dict = OpenTelemetryLogV2Input.from_dict(open_telemetry_log_v2_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
