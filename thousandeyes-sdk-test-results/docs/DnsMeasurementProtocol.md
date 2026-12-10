# DnsMeasurementProtocol

Actual wire transport used to perform the DNS lookup. `tcp` indicates a TCP retry (for example, after a truncated UDP response).

## Enum

* `UNSPECIFIED` (value: `'unspecified'`)
* `UDP` (value: `'udp'`)
* `TCP` (value: `'tcp'`)
* `DOT` (value: `'dot'`)
* `DOH` (value: `'doh'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


