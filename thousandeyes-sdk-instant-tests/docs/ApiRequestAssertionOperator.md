# ApiRequestAssertionOperator

If `name = status-code``, accepted values are [is, is-not]. If `name = response-body``, accepted values are [includes, not-includes, matches, not-matches]`.

## Enum

* `IS` (value: `'is'`)
* `IS_MINUS_NOT` (value: `'is-not'`)
* `INCLUDES` (value: `'includes'`)
* `NOT_MINUS_INCLUDES` (value: `'not-includes'`)
* `MATCHES` (value: `'matches'`)
* `NOT_MINUS_MATCHES` (value: `'not-matches'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


