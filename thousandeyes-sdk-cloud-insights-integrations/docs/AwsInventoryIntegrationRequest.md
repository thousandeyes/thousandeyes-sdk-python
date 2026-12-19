# AwsInventoryIntegrationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the AWS inventory monitoring integration. | 
**role_arn** | **str** | The ARN of the AWS role to be monitored. | 

## Example

```python
from thousandeyes_sdk.cloud_insights_integrations.models.aws_inventory_integration_request import AwsInventoryIntegrationRequest

# Replace with a JSON object for AwsInventoryIntegrationRequest that includes all required properties
json = "{}"
# create an instance of AwsInventoryIntegrationRequest from a JSON string
aws_inventory_integration_request_instance = AwsInventoryIntegrationRequest.from_json(json)
# print the JSON string representation of the object
print(aws_inventory_integration_request_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
aws_inventory_integration_request_dict = aws_inventory_integration_request_instance.to_dict()
# create an instance of AwsInventoryIntegrationRequest from a dict
aws_inventory_integration_request_from_dict = AwsInventoryIntegrationRequest.from_dict(aws_inventory_integration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


