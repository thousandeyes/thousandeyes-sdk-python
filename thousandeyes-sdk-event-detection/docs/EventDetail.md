# EventDetail


## Composed model

`EventDetail` is one of the following types. The value is stored in its `actual_instance` attribute.

- [TargetEventDetail](TargetEventDetail.md)
- [TargetNetworkEventDetail](TargetNetworkEventDetail.md)
- [ProxyEventDetail](ProxyEventDetail.md)
- [DnsEventDetail](DnsEventDetail.md)
- [AgentLocalEventDetail](AgentLocalEventDetail.md)
- [NetworkEventDetail](NetworkEventDetail.md)
- [NetworkPopEventDetail](NetworkPopEventDetail.md)
- [AgentEventDetail](AgentEventDetail.md)
- [ApplicationEventDetail](ApplicationEventDetail.md)
- [WirelessEventDetail](WirelessEventDetail.md)
- [GatewayEventDetail](GatewayEventDetail.md)
- [DnsServerEventDetail](DnsServerEventDetail.md)
- [DnsNameEventDetail](DnsNameEventDetail.md)
- [VpnEventDetail](VpnEventDetail.md)
- [AgentBranchEventDetail](AgentBranchEventDetail.md)
- [DomainEventDetail](DomainEventDetail.md)
- [NameServerEventDetail](NameServerEventDetail.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.event_detection.models.event_detail import EventDetail
from thousandeyes_sdk.event_detection.models.target_event_detail import TargetEventDetail

# Replace with a JSON object for EventDetail that includes all required properties
json = "{}"
# create an instance of EventDetail from a JSON string
event_detail_instance = EventDetail.from_json(json)
# print the JSON string representation of the object
print(event_detail_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(event_detail_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(event_detail_instance.actual_instance, TargetEventDetail):
    print(event_detail_instance.actual_instance.id)
# wrap an instance of one of the types listed above
event_detail_wrapped = EventDetail(actual_instance=event_detail_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
event_detail_dict = event_detail_instance.to_dict()
# create an instance of EventDetail from a dict
event_detail_from_dict = EventDetail.from_dict(event_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


