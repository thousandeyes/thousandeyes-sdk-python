# EndpointTest


## Composed model

`EndpointTest` is one of the following types. The value is stored in its `actual_instance` attribute.

- [EndpointAgentToServerTest](EndpointAgentToServerTest.md)
- [EndpointHttpServerTest](EndpointHttpServerTest.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.endpoint_test_results.models.endpoint_test import EndpointTest
from thousandeyes_sdk.endpoint_test_results.models.endpoint_agent_to_server_test import EndpointAgentToServerTest

# Replace with a JSON object for EndpointTest that includes all required properties
json = "{}"
# create an instance of EndpointTest from a JSON string
endpoint_test_instance = EndpointTest.from_json(json)
# print the JSON string representation of the object
print(endpoint_test_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(endpoint_test_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(endpoint_test_instance.actual_instance, EndpointAgentToServerTest):
    print(endpoint_test_instance.actual_instance.aid)
# wrap an instance of one of the types listed above
endpoint_test_wrapped = EndpointTest(actual_instance=endpoint_test_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
endpoint_test_dict = endpoint_test_instance.to_dict()
# create an instance of EndpointTest from a dict
endpoint_test_from_dict = EndpointTest.from_dict(endpoint_test_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


