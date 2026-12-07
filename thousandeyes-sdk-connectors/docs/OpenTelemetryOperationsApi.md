# thousandeyes_sdk.connectors.OpenTelemetryOperationsApi

All URIs are relative to *https://api.thousandeyes.com/v7*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_open_telemetry_operation**](OpenTelemetryOperationsApi.md#create_open_telemetry_operation) | **POST** /operations/opentelemetry | Create OpenTelemetry Operation
[**delete_open_telemetry_operation**](OpenTelemetryOperationsApi.md#delete_open_telemetry_operation) | **DELETE** /operations/opentelemetry/{id} | Delete OpenTelemetry Operation
[**get_open_telemetry_operation**](OpenTelemetryOperationsApi.md#get_open_telemetry_operation) | **GET** /operations/opentelemetry/{id} | Retrieve OpenTelemetry Operation
[**get_open_telemetry_operations**](OpenTelemetryOperationsApi.md#get_open_telemetry_operations) | **GET** /operations/opentelemetry | List OpenTelemetry Operations
[**update_open_telemetry_operation**](OpenTelemetryOperationsApi.md#update_open_telemetry_operation) | **PUT** /operations/opentelemetry/{id} | Replace OpenTelemetry Operation


# **create_open_telemetry_operation**
> OpenTelemetryOperation create_open_telemetry_operation(open_telemetry_operation, aid=aid)

Create OpenTelemetry Operation

Creates an independent Operation with a server-generated ID. Requires explicit nonempty input.sources; empty selectors are accepted. Unknown/read-only input properties are ignored recursively. Supports metric v1/v2 and log/trace v2. If a create response is lost or times out, reconcile using list/GET and compare candidate configuration before retrying. Existing name uniqueness and SDK mutation retries can produce an already-exists error after an earlier successful create. A matching name alone does not prove request identity; no idempotency/replay-key guarantee is provided. Requires IntegrationsUpdate; account-group/source validation and partner ownership restrictions apply.

### Example

* Bearer Authentication (BearerAuth):

```python
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.connectors.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.thousandeyes.com/v7
# See configuration.py for a list of all supported configuration parameters.
configuration = thousandeyes_sdk.core.Configuration(
    host = "https://api.thousandeyes.com/v7"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = thousandeyes_sdk.core.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    open_telemetry_operation = {"name":"MetricV1 export","enabled":false,"signal":"metric","dataModelVersion":"v1","input":{"sources":["test-result"],"selectors":{"networkAppSyntheticsTests":{"testIds":["12345"]}}},"processors":{"filter":{"attributesFilter":{"exclude":["agent.name"]},"metricsFilter":{"exclude":["http.metrics.availability"]}}}} # OpenTelemetryOperation |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Create OpenTelemetry Operation
        api_response = api_instance.create_open_telemetry_operation(open_telemetry_operation, aid=aid)
        print("The response of OpenTelemetryOperationsApi->create_open_telemetry_operation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenTelemetryOperationsApi->create_open_telemetry_operation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **open_telemetry_operation** | [**OpenTelemetryOperation**](OpenTelemetryOperation.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryOperation**](OpenTelemetryOperation.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Create OpenTelemetry Operation successfully. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_open_telemetry_operation**
> delete_open_telemetry_operation(id, aid=aid)

Delete OpenTelemetry Operation

Deletes the Operation and its association, leaving its Connector intact. Returns 204 on success and 404 when missing. Customer attempts on partner-managed Operations return 403. Requires IntegrationsUpdate; account-group/source validation and partner ownership restrictions apply.

### Example

* Bearer Authentication (BearerAuth):

```python
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.thousandeyes.com/v7
# See configuration.py for a list of all supported configuration parameters.
configuration = thousandeyes_sdk.core.Configuration(
    host = "https://api.thousandeyes.com/v7"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = thousandeyes_sdk.core.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The operation ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Delete OpenTelemetry Operation
        api_instance.delete_open_telemetry_operation(id, aid=aid)
    except Exception as e:
        print("Exception when calling OpenTelemetryOperationsApi->delete_open_telemetry_operation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The operation ID. |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

void (empty response body)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No Content. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_open_telemetry_operation**
> OpenTelemetryOperation get_open_telemetry_operation(id, aid=aid)

Retrieve OpenTelemetry Operation

Returns the full Operation configuration and read-only state. Requires IntegrationsRead; account-group and source access checks also apply.

### Example

* Bearer Authentication (BearerAuth):

```python
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.connectors.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.thousandeyes.com/v7
# See configuration.py for a list of all supported configuration parameters.
configuration = thousandeyes_sdk.core.Configuration(
    host = "https://api.thousandeyes.com/v7"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = thousandeyes_sdk.core.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The operation ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Retrieve OpenTelemetry Operation
        api_response = api_instance.get_open_telemetry_operation(id, aid=aid)
        print("The response of OpenTelemetryOperationsApi->get_open_telemetry_operation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenTelemetryOperationsApi->get_open_telemetry_operation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The operation ID. |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryOperation**](OpenTelemetryOperation.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Retrieve OpenTelemetry Operation successfully. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_open_telemetry_operations**
> OpenTelemetryOperations get_open_telemetry_operations(aid=aid)

List OpenTelemetry Operations

Returns complete accessible Operations in the selected account group, including disabled and unassociated resources. The list is unpaginated. Requires IntegrationsRead; account-group and source access checks also apply.

### Example

* Bearer Authentication (BearerAuth):

```python
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operations import OpenTelemetryOperations
from thousandeyes_sdk.connectors.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.thousandeyes.com/v7
# See configuration.py for a list of all supported configuration parameters.
configuration = thousandeyes_sdk.core.Configuration(
    host = "https://api.thousandeyes.com/v7"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = thousandeyes_sdk.core.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # List OpenTelemetry Operations
        api_response = api_instance.get_open_telemetry_operations(aid=aid)
        print("The response of OpenTelemetryOperationsApi->get_open_telemetry_operations:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenTelemetryOperationsApi->get_open_telemetry_operations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryOperations**](OpenTelemetryOperations.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | List OpenTelemetry Operations successfully. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_open_telemetry_operation**
> OpenTelemetryOperation update_open_telemetry_operation(id, open_telemetry_operation, aid=aid)

Replace OpenTelemetry Operation

Replaces all writable configuration on an existing Operation using the same required fields and optional defaults as create. Omitted/null optional groups, siblings and lists reset to empty selections or no filtering; [] clears supported lists. signal/dataModelVersion are required and must match stored values, otherwise 400. Nonempty selectors for no selected source return 400. Unknown/read-only properties are ignored recursively. A missing Operation returns 404; PUT does not create one. Connector association is unchanged. lastModifiedDate is informational; there are no client ETag/If-Match preconditions. Requires IntegrationsUpdate; account-group/source validation and partner ownership restrictions apply.

### Example

* Bearer Authentication (BearerAuth):

```python
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.connectors.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.thousandeyes.com/v7
# See configuration.py for a list of all supported configuration parameters.
configuration = thousandeyes_sdk.core.Configuration(
    host = "https://api.thousandeyes.com/v7"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization: BearerAuth
configuration = thousandeyes_sdk.core.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The operation ID.
    open_telemetry_operation = {"name":"MetricV1 export","enabled":false,"signal":"metric","dataModelVersion":"v1","input":{"sources":["test-result"],"selectors":{"networkAppSyntheticsTests":{"testIds":["12345"]}}},"processors":{"filter":{"attributesFilter":{"exclude":["agent.name"]},"metricsFilter":{"exclude":["http.metrics.availability"]}}}} # OpenTelemetryOperation |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Replace OpenTelemetry Operation
        api_response = api_instance.update_open_telemetry_operation(id, open_telemetry_operation, aid=aid)
        print("The response of OpenTelemetryOperationsApi->update_open_telemetry_operation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenTelemetryOperationsApi->update_open_telemetry_operation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The operation ID. |
 **open_telemetry_operation** | [**OpenTelemetryOperation**](OpenTelemetryOperation.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryOperation**](OpenTelemetryOperation.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Replace OpenTelemetry Operation successfully. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
