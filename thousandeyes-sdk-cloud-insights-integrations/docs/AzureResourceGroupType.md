# AzureResourceGroupType

Supported Azure resource group types that can be toggled within policy settings. Note that networking is a mandatory resource group type and will be enabled regardless of user configuration.

## Enum

* `AFD` (value: `'afd'`)
* `SECURITY` (value: `'security'`)
* `EXPRESS_MINUS_ROUTE` (value: `'express-route'`)
* `VIRTUAL_MINUS_WAN` (value: `'virtual-wan'`)
* `TRAFFIC_MINUS_MANAGER` (value: `'traffic-manager'`)
* `NETWORKING` (value: `'networking'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


