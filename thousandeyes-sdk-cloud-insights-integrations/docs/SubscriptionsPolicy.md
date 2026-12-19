# SubscriptionsPolicy

Policy document that controls which Azure subscriptions are inventoried. Up to 10 rules can be provided. Rules are evaluated in order; if none match, the defaultAction is applied. 

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rules** | [**List[SubscriptionsPolicyRule]**](SubscriptionsPolicyRule.md) | Ordered list of subscription policy rules. Maximum of 10 entries. | 
**default_action** | [**SubscriptionsPolicyRuleAction**](SubscriptionsPolicyRuleAction.md) |  | 

## Example

```python
from thousandeyes_sdk.cloud_insights_integrations.models.subscriptions_policy import SubscriptionsPolicy

# Replace with a JSON object for SubscriptionsPolicy that includes all required properties
json = "{}"
# create an instance of SubscriptionsPolicy from a JSON string
subscriptions_policy_instance = SubscriptionsPolicy.from_json(json)
# print the JSON string representation of the object
print(subscriptions_policy_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
subscriptions_policy_dict = subscriptions_policy_instance.to_dict()
# create an instance of SubscriptionsPolicy from a dict
subscriptions_policy_from_dict = SubscriptionsPolicy.from_dict(subscriptions_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


