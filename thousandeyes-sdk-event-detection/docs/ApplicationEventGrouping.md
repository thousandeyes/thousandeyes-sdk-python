# ApplicationEventGrouping


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fqdn** | **str** | Fully qualified domain name of the application (for application events). | [optional] [readonly] 

## Example

```python
from thousandeyes_sdk.event_detection.models.application_event_grouping import ApplicationEventGrouping

# Replace with a JSON object for ApplicationEventGrouping that includes all required properties
json = "{}"
# create an instance of ApplicationEventGrouping from a JSON string
application_event_grouping_instance = ApplicationEventGrouping.from_json(json)
# print the JSON string representation of the object
print(application_event_grouping_instance.to_json())

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
application_event_grouping_dict = application_event_grouping_instance.to_dict()
# create an instance of ApplicationEventGrouping from a dict
application_event_grouping_from_dict = ApplicationEventGrouping.from_dict(application_event_grouping_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


