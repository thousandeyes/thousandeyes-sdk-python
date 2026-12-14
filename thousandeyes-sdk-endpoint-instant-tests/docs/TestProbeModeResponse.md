# TestProbeModeResponse

Probe mode returned by network test APIs, only valid when the protocol is set to TCP. Configuration responses return user-selectable values, while result responses may also return resolved driver values.

## Enum

* `AUTO` (value: `'auto'`)
* `SACK` (value: `'sack'`)
* `SYN` (value: `'syn'`)
* `SYN_MINUS_PCAP` (value: `'syn-pcap'`)
* `SYN_MINUS_SOCKET` (value: `'syn-socket'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


