# AlertType

Type of alert being triggered. In multi-layered tests, this value represents the layer the alert relates to. See [Alert Details](https://developer.cisco.com/docs/thousandeyes/retrieve-alert-details/) documentation for a list of possible values

## Enum

* `PAGE_MINUS_LOAD` (value: `'page-load'`)
* `HTTP_MINUS_SERVER` (value: `'http-server'`)
* `END_MINUS_TO_MINUS_END_MINUS_SERVER` (value: `'end-to-end-server'`)
* `END_MINUS_TO_MINUS_END_MINUS_AGENT` (value: `'end-to-end-agent'`)
* `VOICE` (value: `'voice'`)
* `DNS_MINUS_SERVER` (value: `'dns-server'`)
* `DNS_MINUS_TRACE` (value: `'dns-trace'`)
* `DNSSEC` (value: `'dnssec'`)
* `BGP` (value: `'bgp'`)
* `PATH_MINUS_TRACE` (value: `'path-trace'`)
* `FTP` (value: `'ftp'`)
* `SIP_MINUS_SERVER` (value: `'sip-server'`)
* `TRANSACTIONS` (value: `'transactions'`)
* `WEB_MINUS_TRANSACTIONS` (value: `'web-transactions'`)
* `AGENT` (value: `'agent'`)
* `NETWORK_MINUS_OUTAGE` (value: `'network-outage'`)
* `APPLICATION_MINUS_OUTAGE` (value: `'application-outage'`)
* `DEVICE_MINUS_DEVICE` (value: `'device-device'`)
* `DEVICE_MINUS_INTERFACE` (value: `'device-interface'`)
* `ENDPOINT_MINUS_NETWORK_MINUS_SERVER` (value: `'endpoint-network-server'`)
* `ENDPOINT_MINUS_HTTP_MINUS_SERVER` (value: `'endpoint-http-server'`)
* `ENDPOINT_MINUS_PATH_MINUS_TRACE` (value: `'endpoint-path-trace'`)
* `ENDPOINT_MINUS_BROWSER_MINUS_SESSIONS_MINUS_AGENT` (value: `'endpoint-browser-sessions-agent'`)
* `ENDPOINT_MINUS_BROWSER_MINUS_SESSIONS_MINUS_APPLICATION` (value: `'endpoint-browser-sessions-application'`)
* `API` (value: `'api'`)
* `WEB_MINUS_TRANSACTION` (value: `'web-transaction'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


