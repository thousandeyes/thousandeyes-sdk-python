# AwsResourceGroupType

Supported AWS resource group types that can be toggled within policy settings. Note that ec2 is a mandatory resource group type and will be enabled regardless of user configuration.

## Enum

* `CLOUDFRONT` (value: `'cloudfront'`)
* `EC2` (value: `'ec2'`)
* `EKS_MINUS_ECS` (value: `'eks-ecs'`)
* `GLOBAL_MINUS_ACCELERATOR` (value: `'global-accelerator'`)
* `DIRECT_MINUS_CONNECT` (value: `'direct-connect'`)
* `S3_MINUS_BUCKET` (value: `'s3-bucket'`)
* `NETWORK_MINUS_FIREWALL` (value: `'network-firewall'`)
* `GLOBAL_MINUS_NETWORK` (value: `'global-network'`)
* `UNKNOWN` (value: `'unknown'`)

`UNKNOWN` is returned when the API sends a value that this SDK version does not recognize.

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


