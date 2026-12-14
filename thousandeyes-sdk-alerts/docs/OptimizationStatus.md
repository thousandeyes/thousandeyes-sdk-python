# OptimizationStatus

Lifecycle status of the alert rule optimization. This field describes recommendation state; it is not used to represent lookup availability. The alert-rule read operations return only `active`, because an `optimization` object is returned only when an authorized lookup finds an active optimization. The remaining values are the preserved lifecycle vocabulary; they are set by the system or through the ThousandEyes UI and are not returned by these operations.

## Enum

* `ACTIVE` (value: `'active'`)
* `APPLIED` (value: `'applied'`)
* `DISMISSED` (value: `'dismissed'`)
* `EXPIRED` (value: `'expired'`)
* `REJECTED` (value: `'rejected'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


