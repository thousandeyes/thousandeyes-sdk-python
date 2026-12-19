# thousandeyes_sdk.connectors.SplunkHECConnectorsApi

All URIs are relative to *https://api.thousandeyes.com/v7*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_splunk_hec_connector**](SplunkHECConnectorsApi.md#create_splunk_hec_connector) | **POST** /connectors/splunk-hec | Create Splunk HEC Connector
[**delete_splunk_hec_connector**](SplunkHECConnectorsApi.md#delete_splunk_hec_connector) | **DELETE** /connectors/splunk-hec/{id} | Delete Splunk HEC Connector
[**get_splunk_hec_connector**](SplunkHECConnectorsApi.md#get_splunk_hec_connector) | **GET** /connectors/splunk-hec/{id} | Retrieve Splunk HEC Connector
[**get_splunk_hec_connectors**](SplunkHECConnectorsApi.md#get_splunk_hec_connectors) | **GET** /connectors/splunk-hec | List Splunk HEC Connectors
[**list_splunk_hec_connector_operations**](SplunkHECConnectorsApi.md#list_splunk_hec_connector_operations) | **GET** /connectors/splunk-hec/{id}/operations | Retrieve the assigned operation
[**set_splunk_hec_connector_operations**](SplunkHECConnectorsApi.md#set_splunk_hec_connector_operations) | **PUT** /connectors/splunk-hec/{id}/operations | Replace assigned Operation
[**update_splunk_hec_connector**](SplunkHECConnectorsApi.md#update_splunk_hec_connector) | **PUT** /connectors/splunk-hec/{id} | Update Splunk HEC Connector


# **create_splunk_hec_connector**
> SplunkHecConnector create_splunk_hec_connector(splunk_hec_connector, aid=aid)

Create Splunk HEC Connector

Creates a Splunk HEC connector.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.splunk_hec_connector import SplunkHecConnector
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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    splunk_hec_connector = thousandeyes_sdk.connectors.SplunkHecConnector.from_json(r'''{
  "type" : "splunk-hec",
  "name" : "Splunk HEC export",
  "target" : "https://splunk.example.com:8088/services/collector",
  "authentication" : {
    "type" : "splunk-hec-token",
    "token" : "replace-with-hec-token"
  }
}''') # SplunkHecConnector |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Create Splunk HEC Connector
        api_response = api_instance.create_splunk_hec_connector(splunk_hec_connector, aid=aid)
        print("The response of SplunkHECConnectorsApi->create_splunk_hec_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->create_splunk_hec_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **splunk_hec_connector** | [**SplunkHecConnector**](SplunkHecConnector.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**SplunkHecConnector**](SplunkHecConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created Splunk HEC connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | A connector with the same name and type already exists in the account group. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_splunk_hec_connector**
> delete_splunk_hec_connector(id, aid=aid)

Delete Splunk HEC Connector

Deletes the Splunk HEC connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.  The associated operation is retained.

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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Delete Splunk HEC Connector
        api_instance.delete_splunk_hec_connector(id, aid=aid)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->delete_splunk_hec_connector: %s\n" % e)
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

# **get_splunk_hec_connector**
> SplunkHecConnector get_splunk_hec_connector(id, aid=aid)

Retrieve Splunk HEC Connector

Returns the Splunk HEC connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.splunk_hec_connector import SplunkHecConnector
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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Retrieve Splunk HEC Connector
        api_response = api_instance.get_splunk_hec_connector(id, aid=aid)
        print("The response of SplunkHECConnectorsApi->get_splunk_hec_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->get_splunk_hec_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**SplunkHecConnector**](SplunkHecConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The requested Splunk HEC connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_splunk_hec_connectors**
> SplunkHecConnectors get_splunk_hec_connectors(aid=aid)

List Splunk HEC Connectors

Returns a list of Splunk HEC connectors.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *View connectors and operations* permission (`INTEGRATIONS_ALL_READ`).  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.splunk_hec_connectors import SplunkHecConnectors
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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # List Splunk HEC Connectors
        api_response = api_instance.get_splunk_hec_connectors(aid=aid)
        print("The response of SplunkHECConnectorsApi->get_splunk_hec_connectors:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->get_splunk_hec_connectors: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**SplunkHecConnectors**](SplunkHecConnectors.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | A list of Splunk HEC connectors. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_splunk_hec_connector_operations**
> OperationAssignments list_splunk_hec_connector_operations(id, aid=aid)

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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Retrieve the assigned operation
        api_response = api_instance.list_splunk_hec_connector_operations(id, aid=aid)
        print("The response of SplunkHECConnectorsApi->list_splunk_hec_connector_operations:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->list_splunk_hec_connector_operations: %s\n" % e)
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

# **set_splunk_hec_connector_operations**
> OperationAssignments set_splunk_hec_connector_operations(id, request_body, aid=aid)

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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    request_body = ["cb1b8033-ea2d-4e9b-a920-fe87850693cf"] # List[str] |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Replace assigned Operation
        api_response = api_instance.set_splunk_hec_connector_operations(id, request_body, aid=aid)
        print("The response of SplunkHECConnectorsApi->set_splunk_hec_connector_operations:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->set_splunk_hec_connector_operations: %s\n" % e)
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

# **update_splunk_hec_connector**
> SplunkHecConnector update_splunk_hec_connector(id, splunk_hec_connector, aid=aid)

Update Splunk HEC Connector

Updates the Splunk HEC connector specified by ID.  **Required permissions**  For access requirements that apply to all API operations, see [API access and permissions](https://developer.cisco.com/docs/thousandeyes/v7/authentication/#api-access-and-permissions).  This operation requires the *Edit connectors and operations* permission (`INTEGRATIONS_ALL_UPDATE`).  This operation is unavailable when the `READ_ONLY` restriction applies.  If a permission required for the request is missing, the API returns `403 Forbidden`.

### Example

* Bearer Authentication (BearerAuth):

```python
import os
import thousandeyes_sdk.core
import thousandeyes_sdk.connectors
from thousandeyes_sdk.connectors.models.splunk_hec_connector import SplunkHecConnector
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
    api_instance = thousandeyes_sdk.connectors.SplunkHECConnectorsApi(api_client)
    id = 'cb1b8033-ea2d-4e9b-a920-fe87850693cf' # str | The connector ID.
    splunk_hec_connector = thousandeyes_sdk.connectors.SplunkHecConnector.from_json(r'''{
  "type" : "splunk-hec",
  "name" : "Splunk HEC export",
  "target" : "https://splunk.example.com:8088/services/collector",
  "authentication" : {
    "type" : "splunk-hec-token",
    "token" : "replace-with-hec-token"
  }
}''') # SplunkHecConnector |
    aid = '1234' # str | A unique identifier associated with your account group. You can retrieve your `AccountGroupId` from the `/account-groups` endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. (optional)

    try:
        # Update Splunk HEC Connector
        api_response = api_instance.update_splunk_hec_connector(id, splunk_hec_connector, aid=aid)
        print("The response of SplunkHECConnectorsApi->update_splunk_hec_connector:\n")
        pprint(api_response)
    except ApiException as e:
        print("Exception when calling SplunkHECConnectorsApi->update_splunk_hec_connector: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| The connector ID. |
 **splunk_hec_connector** | [**SplunkHecConnector**](SplunkHecConnector.md)|  |
 **aid** | **str**| A unique identifier associated with your account group. You can retrieve your &#x60;AccountGroupId&#x60; from the &#x60;/account-groups&#x60; endpoint. Note that you must be assigned to the target account group. Specifying this parameter without being assigned to the target account group will result in an error response. | [optional]

### Return type

[**SplunkHecConnector**](SplunkHecConnector.md)

### Authorization

[BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/hal+json, application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The updated Splunk HEC connector. |  -  |
**400** | Bad Request |  -  |
**401** | Unauthorized |  -  |
**403** | Insufficient permissions to query endpoint |  -  |
**404** | Not found |  -  |
**409** | A connector with the same name and type already exists in the account group. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)
