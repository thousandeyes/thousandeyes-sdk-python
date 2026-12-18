# UnitAllocationSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**used** | **int** | The total number of allocation units used. | [optional] 
**projected** | **int** | The total number of projected allocation units. | [optional] 
**allocations** | [**List[AllocationUnitUsageBreakdown]**](AllocationUnitUsageBreakdown.md) |  | [optional] 

## Example

```python
from thousandeyes_sdk.usage.models.unit_allocation_summary import UnitAllocationSummary

# Replace with a JSON object for UnitAllocationSummary that includes all required properties
json = "{}"
# create an instance of UnitAllocationSummary from a JSON string
unit_allocation_summary_instance = UnitAllocationSummary.from_json(json)
# print the JSON string representation of the object
print(unit_allocation_summary_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
unit_allocation_summary_dict = unit_allocation_summary_instance.to_dict()
# create an instance of UnitAllocationSummary from a dict
unit_allocation_summary_from_dict = UnitAllocationSummary.from_dict(unit_allocation_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


