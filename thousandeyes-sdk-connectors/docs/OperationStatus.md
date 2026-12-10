# OperationStatus

The connectivity status of the operation to its target endpoint. Indicates whether the operation can successfully connect and communicate with the target URL. Values: 'pending' (initial state, not yet tested), 'connected' (successfully connected), 'failing' (connection or execution issues), 'unverified' (not yet verified/tested).

## Enum

* `PENDING` (value: `'pending'`)
* `CONNECTED` (value: `'connected'`)
* `FAILING` (value: `'failing'`)
* `UNVERIFIED` (value: `'unverified'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


