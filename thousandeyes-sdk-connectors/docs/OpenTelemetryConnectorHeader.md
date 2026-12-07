# OpenTelemetryConnectorHeader


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Header name. Matching for authorization precedence is case-insensitive. Existing restrictions reject host, :authority, connection, content-length, transfer-encoding, upgrade, forwarded, thousandeyesuser and names prefixed x-forwarded- or x-thousandeyes-, ignoring case and surrounding whitespace. |
**value** | **str** | String header value. Reads are masked. Preserve a stored value with ***** under the existing exact-name/occurrence matching rules; ambiguous partially masked repeated names are rejected. |

## Example

```python
from thousandeyes_sdk.connectors.models.open_telemetry_connector_header import OpenTelemetryConnectorHeader

# TODO update the JSON string below
json = "{}"
# create an instance of OpenTelemetryConnectorHeader from a JSON string
open_telemetry_connector_header_instance = OpenTelemetryConnectorHeader.from_json(json)
# print the JSON string representation of the object
print(OpenTelemetryConnectorHeader.to_json())

# convert the object into a dict
open_telemetry_connector_header_dict = open_telemetry_connector_header_instance.to_dict()
# create an instance of OpenTelemetryConnectorHeader from a dict
open_telemetry_connector_header_from_dict = OpenTelemetryConnectorHeader.from_dict(open_telemetry_connector_header_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
