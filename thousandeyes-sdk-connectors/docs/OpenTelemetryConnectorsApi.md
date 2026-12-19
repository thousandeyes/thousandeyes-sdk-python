# thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi

All URIs are relative to *https://api.thousandeyes.com/v7*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_open_telemetry_connector**](OpenTelemetryConnectorsApi.md#create_open_telemetry_connector) | **POST** /connectors/opentelemetry | Create OpenTelemetry Connector
[**delete_open_telemetry_connector**](OpenTelemetryConnectorsApi.md#delete_open_telemetry_connector) | **DELETE** /connectors/opentelemetry/{id} | Delete OpenTelemetry Connector
[**get_open_telemetry_connector**](OpenTelemetryConnectorsApi.md#get_open_telemetry_connector) | **GET** /connectors/opentelemetry/{id} | Retrieve OpenTelemetry Connector
[**get_open_telemetry_connectors**](OpenTelemetryConnectorsApi.md#get_open_telemetry_connectors) | **GET** /connectors/opentelemetry | List OpenTelemetry Connectors
[**list_open_telemetry_connector_operations**](OpenTelemetryConnectorsApi.md#list_open_telemetry_connector_operations) | **GET** /connectors/opentelemetry/{id}/operations | Retrieve the assigned operation
[**set_open_telemetry_connector_operations**](OpenTelemetryConnectorsApi.md#set_open_telemetry_connector_operations) | **PUT** /connectors/opentelemetry/{id}/operations | Replace assigned Operation
[**update_open_telemetry_connector**](OpenTelemetryConnectorsApi.md#update_open_telemetry_connector) | **PUT** /connectors/opentelemetry/{id} | Update OpenTelemetry Connector


# **create_open_telemetry_connector**
> OpenTelemetryConnector create_open_telemetry_connector(open_telemetry_connector, aid=aid)

Create OpenTelemetry Connector

Creates an OpenTelemetry connector.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_connector import OpenTelemetryConnector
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    open_telemetry_connector = thousandeyes_sdk.connectors.OpenTelemetryConnector.from_json(r'''{
  "type" : "opentelemetry",
  "name" : "OTLP export",
  "transport" : "http",
  "target" : "https://collector.example.com/v1/metrics",
  "authentication" : {
    "type" : "bearer-token",
    "token" : "replace-with-token"
  }
}''') # OpenTelemetryConnector |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Create OpenTelemetry Connector
        api_response = api_instance.create_open_telemetry_connector(open_telemetry_connector, aid=aid)
        print("The response of OpenTelemetryConnectorsApi->create_open_telemetry_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->create_open_telemetry_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **open_telemetry_connector** | [**OpenTelemetryConnector**](OpenTelemetryConnector.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryConnector**](OpenTelemetryConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created OpenTelemetry connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | A connector with the same name and type already exists in the account group. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_open_telemetry_connector**
> delete_open_telemetry_connector(id, aid=aid)

Delete OpenTelemetry Connector

Deletes the OpenTelemetry connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.  The associated operation is retained.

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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Delete OpenTelemetry Connector
        api_instance.delete_open_telemetry_connector(id, aid=aid)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->delete_open_telemetry_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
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

# **get_open_telemetry_connector**
> OpenTelemetryConnector get_open_telemetry_connector(id, aid=aid)

Retrieve OpenTelemetry Connector

Returns the OpenTelemetry connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_connector import OpenTelemetryConnector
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Retrieve OpenTelemetry Connector
        api_response = api_instance.get_open_telemetry_connector(id, aid=aid)
        print("The response of OpenTelemetryConnectorsApi->get_open_telemetry_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->get_open_telemetry_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryConnector**](OpenTelemetryConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requested OpenTelemetry connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_open_telemetry_connectors**
> OpenTelemetryConnectors get_open_telemetry_connectors(aid=aid)

List OpenTelemetry Connectors

Returns a list of OpenTelemetry connectors.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_connectors import OpenTelemetryConnectors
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # List OpenTelemetry Connectors
        api_response = api_instance.get_open_telemetry_connectors(aid=aid)
        print("The response of OpenTelemetryConnectorsApi->get_open_telemetry_connectors:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->get_open_telemetry_connectors: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryConnectors**](OpenTelemetryConnectors.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of OpenTelemetry connectors. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_open_telemetry_connector_operations**
> OperationAssignments list_open_telemetry_connector_operations(id, aid=aid)

Retrieve the assigned operation

Returns the operation assigned to the connector, if any.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.  Use `operations` for typed operation references. The deprecated `items` field contains IDs for compatibility with existing clients.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.operation_assignments import OperationAssignments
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Retrieve the assigned operation
        api_response = api_instance.list_open_telemetry_connector_operations(id, aid=aid)
        print("The response of OpenTelemetryConnectorsApi->list_open_telemetry_connector_operations:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->list_open_telemetry_connector_operations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OperationAssignments**](OperationAssignments.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The operation assignment for the connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_open_telemetry_connector_operations**
> OperationAssignments set_open_telemetry_connector_operations(id, request_body, aid=aid)

Replace assigned Operation

Assigns an operation to the connector, replacing any existing assignment.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.  An empty list removes the assignment. Assignment changes leave enabled unchanged. Unassigned operations do not export data.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.operation_assignments import OperationAssignments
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    request_body = ["cb1b8033-ea2d-4e9b-a920-fe87850693cf"] # List[str] |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Replace assigned Operation
        api_response = api_instance.set_open_telemetry_connector_operations(id, request_body, aid=aid)
        print("The response of OpenTelemetryConnectorsApi->set_open_telemetry_connector_operations:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->set_open_telemetry_connector_operations: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **request_body** | **List[str]**|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OperationAssignments**](OperationAssignments.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated operation assignment. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_open_telemetry_connector**
> OpenTelemetryConnector update_open_telemetry_connector(id, open_telemetry_connector, aid=aid)

Update OpenTelemetry Connector

Updates the OpenTelemetry connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.open_telemetry_connector import OpenTelemetryConnector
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
    api_instance = thousandeyes_sdk.connectors.OpenTelemetryConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    open_telemetry_connector = thousandeyes_sdk.connectors.OpenTelemetryConnector.from_json(r'''{
  "type" : "opentelemetry",
  "name" : "OTLP export",
  "transport" : "http",
  "target" : "https://collector.example.com/v1/metrics",
  "authentication" : {
    "type" : "bearer-token",
    "token" : "replace-with-token"
  }
}''') # OpenTelemetryConnector |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Update OpenTelemetry Connector
        api_response = api_instance.update_open_telemetry_connector(id, open_telemetry_connector, aid=aid)
        print("The response of OpenTelemetryConnectorsApi->update_open_telemetry_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling OpenTelemetryConnectorsApi->update_open_telemetry_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **open_telemetry_connector** | [**OpenTelemetryConnector**](OpenTelemetryConnector.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**OpenTelemetryConnector**](OpenTelemetryConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated OpenTelemetry connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | A connector with the same name and type already exists in the account group. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
