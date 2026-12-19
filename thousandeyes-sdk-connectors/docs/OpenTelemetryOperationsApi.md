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

Creates an OpenTelemetry operation.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  Selecting network/app synthetics tests by test ID also requires the *View tests* permission (`SETTINGS_TESTS_READ`).  Selecting Endpoint Experience tests by test ID also requires the *View endpoint experience tests* permission (`SETTINGS_ENDPOINT_TESTS_READ`).  Selecting Endpoint Experience tests or their tags, selecting Endpoint Agent tags, or exporting `web-rtc` also requires all of the following permissions:  * *View endpoint experience data that identifies Endpoint Agents* (`VIEWS_ENDPOINT_AGENTS_PII_AGENT_DATA`) * *View endpoint experience data that identifies users* (`VIEWS_ENDPOINT_AGENTS_PII_USER_DATA`) * *View endpoint experience data that identifies location* (`VIEWS_ENDPOINT_AGENTS_PII_LOCATION_DATA`) * *View endpoint experience data that identifies network* (`VIEWS_ENDPOINT_AGENTS_PII_NETWORK_DATA`) * *View endpoint experience data that identifies visited pages* (`VIEWS_ENDPOINT_AGENTS_PII_PAGE_DATA`)  Exporting `activity-log` also requires the *View activity log for all users in account group* permission (`AUDIT_USER_EVENTS_READ_ALL_USERS_IN_ACCOUNT`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.core.exceptions import ApiException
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
configuration.access_token = os.environ["BEARER_TOKEN"]

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    open_telemetry_operation = thousandeyes_sdk.connectors.OpenTelemetryOperation.from_json(r'''{
  "name" : "MetricV1 export",
  "enabled" : false,
  "signal" : "metric",
  "dataModelVersion" : "v1",
  "input" : {
    "sources" : [ "test-result" ],
    "selectors" : {
      "networkAppSyntheticsTests" : {
        "testIds" : [ "12345" ]
      }
    }
  },
  "processors" : {
    "filter" : {
      "attributes" : {
        "exclude" : [ "agent.name" ]
      },
      "metrics" : {
        "exclude" : [ "http.metrics.availability" ]
      }
    }
  }
}''') # OpenTelemetryOperation |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Create OpenTelemetry Operation
        api_response = api_instance.create_open_telemetry_operation(open_telemetry_operation, aid=aid)
        print("The response of OpenTelemetryOperationsApi->create_open_telemetry_operation:\n")
        pprint(api_response)
    except ApiException as e:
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
**201** | The created OpenTelemetry operation. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | An operation with the same name already exists in the account group. |  -  |
**412** | The maximum number of operations has been reached. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_open_telemetry_operation**
> delete_open_telemetry_operation(id, aid=aid)

Delete OpenTelemetry Operation

Deletes the OpenTelemetry operation specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.  The associated connector is retained.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.core.exceptions import ApiException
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
configuration.access_token = os.environ["BEARER_TOKEN"]

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The operation ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Delete OpenTelemetry Operation
        api_instance.delete_open_telemetry_operation(id, aid=aid)
    except ApiException as e:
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

Returns the OpenTelemetry operation specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.core.exceptions import ApiException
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
configuration.access_token = os.environ["BEARER_TOKEN"]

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
    except ApiException as e:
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
**200** | The requested OpenTelemetry operation. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_open_telemetry_operations**
> OpenTelemetryOperations get_open_telemetry_operations(aid=aid)

List OpenTelemetry Operations

Returns all OpenTelemetry operations in the account group, including disabled and unassigned operations.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operations import OpenTelemetryOperations
from thousandeyes_sdk.core.exceptions import ApiException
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
configuration.access_token = os.environ["BEARER_TOKEN"]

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
    except ApiException as e:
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
**200** | A list of OpenTelemetry operations. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_open_telemetry_operation**
> OpenTelemetryOperation update_open_telemetry_operation(id, open_telemetry_operation, aid=aid)

Replace OpenTelemetry Operation

Replaces the OpenTelemetry operation specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  Selecting network/app synthetics tests by test ID also requires the *View tests* permission (`SETTINGS_TESTS_READ`).  Selecting Endpoint Experience tests by test ID also requires the *View endpoint experience tests* permission (`SETTINGS_ENDPOINT_TESTS_READ`).  Selecting Endpoint Experience tests or their tags, selecting Endpoint Agent tags, or exporting `web-rtc` also requires all of the following permissions:  * *View endpoint experience data that identifies Endpoint Agents* (`VIEWS_ENDPOINT_AGENTS_PII_AGENT_DATA`) * *View endpoint experience data that identifies users* (`VIEWS_ENDPOINT_AGENTS_PII_USER_DATA`) * *View endpoint experience data that identifies location* (`VIEWS_ENDPOINT_AGENTS_PII_LOCATION_DATA`) * *View endpoint experience data that identifies network* (`VIEWS_ENDPOINT_AGENTS_PII_NETWORK_DATA`) * *View endpoint experience data that identifies visited pages* (`VIEWS_ENDPOINT_AGENTS_PII_PAGE_DATA`)  Exporting `activity-log` also requires the *View activity log for all users in account group* permission (`AUDIT_USER_EVENTS_READ_ALL_USERS_IN_ACCOUNT`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.  Omitted optional settings are reset.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_operation import OpenTelemetryOperation
from thousandeyes_sdk.core.exceptions import ApiException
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
configuration.access_token = os.environ["BEARER_TOKEN"]

# Enter a context with an instance of the API client
with thousandeyes_sdk.core.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryOperationsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The operation ID.
    open_telemetry_operation = thousandeyes_sdk.connectors.OpenTelemetryOperation.from_json(r'''{
  "name" : "MetricV1 export",
  "enabled" : false,
  "signal" : "metric",
  "dataModelVersion" : "v1",
  "input" : {
    "sources" : [ "test-result" ],
    "selectors" : {
      "networkAppSyntheticsTests" : {
        "testIds" : [ "12345" ]
      }
    }
  },
  "processors" : {
    "filter" : {
      "attributes" : {
        "exclude" : [ "agent.name" ]
      },
      "metrics" : {
        "exclude" : [ "http.metrics.availability" ]
      }
    }
  }
}''') # OpenTelemetryOperation |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Replace OpenTelemetry Operation
        api_response = api_instance.update_open_telemetry_operation(id, open_telemetry_operation, aid=aid)
        print("The response of OpenTelemetryOperationsApi->update_open_telemetry_operation:\n")
        pprint(api_response)
    except ApiException as e:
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
**200** | The updated OpenTelemetry operation. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | An operation with the same name already exists in the account group. |  -  |
**412** | The operation changed while the update was being processed. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
