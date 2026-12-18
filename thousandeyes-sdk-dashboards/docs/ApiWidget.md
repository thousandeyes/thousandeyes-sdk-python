# ApiWidget


## Composed model

`ApiWidget` is one of the following types. The value is stored in its `actual_instance` attribute.

- [ApiAgentStatusWidget](ApiAgentStatusWidget.md)
- [ApiAlertListWidget](ApiAlertListWidget.md)
- [ApiBoxAndWhiskersWidget](ApiBoxAndWhiskersWidget.md)
- [ApiColorGridWidget](ApiColorGridWidget.md)
- [ApiGeoMapWidget](ApiGeoMapWidget.md)
- [ApiGroupedBarchartWidget](ApiGroupedBarchartWidget.md)
- [ApiHeatmapWidget](ApiHeatmapWidget.md)
- [ApiListWidget](ApiListWidget.md)
- [ApiMultiMetricTableWidget](ApiMultiMetricTableWidget.md)
- [ApiNumbersCardWidget](ApiNumbersCardWidget.md)
- [ApiPieChartWidget](ApiPieChartWidget.md)
- [ApiStackedAreaChartWidget](ApiStackedAreaChartWidget.md)
- [ApiStackedBarchartWidget](ApiStackedBarchartWidget.md)
- [ApiTableWidget](ApiTableWidget.md)
- [ApiTestTableWidget](ApiTestTableWidget.md)
- [ApiTimeseriesWidget](ApiTimeseriesWidget.md)

The `type` property determines which type is used.

## Example

```python
from thousandeyes_sdk.dashboards.models.api_widget import ApiWidget
from thousandeyes_sdk.dashboards.models.api_agent_status_widget import ApiAgentStatusWidget

# Replace with a JSON object for ApiWidget that includes all required properties
json = "{}"
# create an instance of ApiWidget from a JSON string
api_widget_instance = ApiWidget.from_json(json)
# print the JSON string representation of the object
print(api_widget_instance.to_json())
# the deserialized value is an instance of one of the types listed above
print(type(api_widget_instance.actual_instance).__name__)
# read the fields through actual_instance; the wrapper has no fields of its own, so check the type first
if isinstance(api_widget_instance.actual_instance, ApiAgentStatusWidget):
    print(api_widget_instance.actual_instance.id)
# wrap an instance of one of the types listed above
api_widget_wrapped = ApiWidget(actual_instance=api_widget_instance.actual_instance)

# convert the object into a dict; read-only fields are omitted
# pass include_read_only=True to include read-only and null-valued fields
# pass use_enum_values=True to get enum fields as plain values (strings or numbers)
# This response view may include unset nulls and read-only fields; build update requests separately.
api_widget_dict = api_widget_instance.to_dict()
# create an instance of ApiWidget from a dict
api_widget_from_dict = ApiWidget.from_dict(api_widget_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


