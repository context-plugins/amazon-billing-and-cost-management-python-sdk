# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonBillingAndCostManagementClient](amazon_billing_and_cost_management/client.py)

## AnomalyDetection

> Source: [AnomalyDetection](amazon_billing_and_cost_management/apis/anomaly_detection.py)

<details>
<summary><code>def create_anomaly_monitor(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAnomalyMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cost anomaly detection monitor with the requested type and monitor specification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detection.with_raw_response.create_anomaly_monitor(
    XAmzTarget.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalyMonitorErrorBody
```

**Async**

```python
result = await async_client.anomaly_detection.with_raw_response.create_anomaly_monitor(
    XAmzTarget.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalyMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_monitor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_anomaly_subscription(x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAnomalySubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a time frequency for receiving notifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detection.with_raw_response.create_anomaly_subscription(
    XAmzTargetCreateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalySubscriptionErrorBody
```

**Async**

```python
result = await async_client.anomaly_detection.with_raw_response.create_anomaly_subscription(
    XAmzTargetCreateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalySubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAnomalySubscriptionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_create_anomaly_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_anomalies(x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAnomaliesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all of the cost anomalies detected on your account during the time period that's specified by the DateInterval object. Anomalies are available for up to 90 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_detection.with_raw_response.get_anomalies(
    XAmzTargetGetAnomalies.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomaliesErrorBody
```

**Async**

```python
result = await async_client.anomaly_detection.with_raw_response.get_anomalies(
    XAmzTargetGetAnomalies.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomaliesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAnomaliesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomalies.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAnomaliesErrorBody](amazon_billing_and_cost_management/errors/get_anomalies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAnomaliesErrorBody](amazon_billing_and_cost_management/errors/get_anomalies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnomalyMonitorApi

> Source: [AnomalyMonitorApi](amazon_billing_and_cost_management/apis/anomaly_monitor_api.py)

<details>
<summary><code>def create_anomaly_monitor2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAnomalyMonitor2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cost anomaly detection monitor with the requested type and monitor specification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_monitor_api.with_raw_response.create_anomaly_monitor2(
    XAmzTarget.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalyMonitor2ErrorBody
```

**Async**

```python
result = await async_client.anomaly_monitor_api.with_raw_response.create_anomaly_monitor2(
    XAmzTarget.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalyMonitor2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateAnomalyMonitor2ErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_monitor2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAnomalyMonitor2ErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_monitor2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_anomaly_monitor(x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAnomalyMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cost anomaly monitor.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_monitor_api.with_raw_response.delete_anomaly_monitor(
    XAmzTargetDeleteAnomalyMonitor.AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalyMonitorErrorBody
```

**Async**

```python
result = await async_client.anomaly_monitor_api.with_raw_response.delete_anomaly_monitor(
    XAmzTargetDeleteAnomalyMonitor.AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalyMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAnomalyMonitorOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_anomaly_monitor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/delete_anomaly_monitor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/delete_anomaly_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_anomaly_monitors(x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAnomalyMonitorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_monitor_api.with_raw_response.get_anomaly_monitors(
    XAmzTargetGetAnomalyMonitors.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_MONITORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomalyMonitorsErrorBody
```

**Async**

```python
result = await async_client.anomaly_monitor_api.with_raw_response.get_anomaly_monitors(
    XAmzTargetGetAnomalyMonitors.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_MONITORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomalyMonitorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAnomalyMonitorsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomaly_monitors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAnomalyMonitorsErrorBody](amazon_billing_and_cost_management/errors/get_anomaly_monitors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAnomalyMonitorsErrorBody](amazon_billing_and_cost_management/errors/get_anomaly_monitors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_anomaly_monitor(x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAnomalyMonitorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change anomalies detected in the past.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_monitor_api.with_raw_response.update_anomaly_monitor(
    XAmzTargetUpdateAnomalyMonitor.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalyMonitorErrorBody
```

**Async**

```python
result = await async_client.anomaly_monitor_api.with_raw_response.update_anomaly_monitor(
    XAmzTargetUpdateAnomalyMonitor.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_MONITOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalyMonitorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAnomalyMonitorOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_anomaly_monitor.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/update_anomaly_monitor_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAnomalyMonitorErrorBody](amazon_billing_and_cost_management/errors/update_anomaly_monitor_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AnomalySubscriptionApi

> Source: [AnomalySubscriptionApi](amazon_billing_and_cost_management/apis/anomaly_subscription_api.py)

<details>
<summary><code>def create_anomaly_subscription2(x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAnomalySubscription2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a time frequency for receiving notifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_subscription_api.with_raw_response.create_anomaly_subscription2(
    XAmzTargetCreateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalySubscription2ErrorBody
```

**Async**

```python
result = await async_client.anomaly_subscription_api.with_raw_response.create_anomaly_subscription2(
    XAmzTargetCreateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_CREATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnomalySubscription2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAnomalySubscriptionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_create_anomaly_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateAnomalySubscription2ErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_subscription2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAnomalySubscription2ErrorBody](amazon_billing_and_cost_management/errors/create_anomaly_subscription2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_anomaly_subscription(x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAnomalySubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cost anomaly subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_subscription_api.with_raw_response.delete_anomaly_subscription(
    XAmzTargetDeleteAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalySubscriptionErrorBody
```

**Async**

```python
result = await async_client.anomaly_subscription_api.with_raw_response.delete_anomaly_subscription(
    XAmzTargetDeleteAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_DELETE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnomalySubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAnomalySubscriptionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_anomaly_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/delete_anomaly_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/delete_anomaly_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_anomaly_subscriptions(x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAnomalySubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_subscription_api.with_raw_response.get_anomaly_subscriptions(
    XAmzTargetGetAnomalySubscriptions.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomalySubscriptionsErrorBody
```

**Async**

```python
result = await async_client.anomaly_subscription_api.with_raw_response.get_anomaly_subscriptions(
    XAmzTargetGetAnomalySubscriptions.AWS_INSIGHTS_INDEX_SERVICE_GET_ANOMALY_SUBSCRIPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAnomalySubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAnomalySubscriptionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomaly_subscriptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAnomalySubscriptionsErrorBody](amazon_billing_and_cost_management/errors/get_anomaly_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAnomalySubscriptionsErrorBody](amazon_billing_and_cost_management/errors/get_anomaly_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_anomaly_subscription(x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAnomalySubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are unchanged. The JSON below describes the generic construct for each type. See Request Parameters for possible values as they apply to AnomalySubscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.anomaly_subscription_api.with_raw_response.update_anomaly_subscription(
    XAmzTargetUpdateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalySubscriptionErrorBody
```

**Async**

```python
result = await async_client.anomaly_subscription_api.with_raw_response.update_anomaly_subscription(
    XAmzTargetUpdateAnomalySubscription.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_ANOMALY_SUBSCRIPTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnomalySubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAnomalySubscriptionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_anomaly_subscription.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/update_anomaly_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAnomalySubscriptionErrorBody](amazon_billing_and_cost_management/errors/update_anomaly_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillEstimate

> Source: [BillEstimate](amazon_billing_and_cost_management/apis/bill_estimate.py)

<details>
<summary><code>def create_bill_estimate(x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBillEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a Bill estimate from a Bill scenario. In the Bill scenario you can model usage addition, usage changes, and usage removal. You can also model commitment addition and commitment removal. After all changes in a Bill scenario is made satisfactorily, you can call this API with a Bill scenario ID to generate the Bill estimate. Bill estimate calculates the pre-tax cost for your consolidated billing family, incorporating all modeled usage and commitments alongside existing usage and commitments from your most recent completed anniversary bill, with any applicable discounts applied.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_estimate.with_raw_response.create_bill_estimate(
    XAmzTargetAwsCostExplorerServiceBillEstimateApi.AWSBCM_PRICING_CALCULATOR_CREATE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillEstimateErrorBody
```

**Async**

```python
result = await async_client.bill_estimate.with_raw_response.create_bill_estimate(
    XAmzTargetAwsCostExplorerServiceBillEstimateApi.AWSBCM_PRICING_CALCULATOR_CREATE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_estimate_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateBillEstimateErrorBody](amazon_billing_and_cost_management/errors/create_bill_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBillEstimateErrorBody](amazon_billing_and_cost_management/errors/create_bill_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_bill_estimate(x_amz_target: XAmzTargetDeleteBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBillEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_estimate.with_raw_response.delete_bill_estimate(
    XAmzTargetDeleteBillEstimate.AWSBCM_PRICING_CALCULATOR_DELETE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillEstimateErrorBody
```

**Async**

```python
result = await async_client.bill_estimate.with_raw_response.delete_bill_estimate(
    XAmzTargetDeleteBillEstimate.AWSBCM_PRICING_CALCULATOR_DELETE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBillEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_bill_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteBillEstimateErrorBody](amazon_billing_and_cost_management/errors/delete_bill_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBillEstimateErrorBody](amazon_billing_and_cost_management/errors/delete_bill_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bill_estimate(x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBillEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details of a specific bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_estimate.with_raw_response.get_bill_estimate(
    XAmzTargetGetBillEstimate.AWSBCM_PRICING_CALCULATOR_GET_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillEstimateErrorBody
```

**Async**

```python
result = await async_client.bill_estimate.with_raw_response.get_bill_estimate(
    XAmzTargetGetBillEstimate.AWSBCM_PRICING_CALCULATOR_GET_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBillEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_bill_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetBillEstimateErrorBody](amazon_billing_and_cost_management/errors/get_bill_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBillEstimateErrorBody](amazon_billing_and_cost_management/errors/get_bill_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_estimates(x_amz_target: XAmzTargetListBillEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillEstimatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all bill estimates for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_estimate.with_raw_response.list_bill_estimates(
    XAmzTargetListBillEstimates.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimatesErrorBody
```

**Async**

```python
result = await async_client.bill_estimate.with_raw_response.list_bill_estimates(
    XAmzTargetListBillEstimates.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillEstimatesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillEstimatesErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillEstimatesErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_bill_estimate(x_amz_target: XAmzTargetUpdateBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBillEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_estimate.with_raw_response.update_bill_estimate(
    XAmzTargetUpdateBillEstimate.AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillEstimateErrorBody
```

**Async**

```python
result = await async_client.bill_estimate.with_raw_response.update_bill_estimate(
    XAmzTargetUpdateBillEstimate.AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBillEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_bill_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBillEstimateErrorBody](amazon_billing_and_cost_management/errors/update_bill_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBillEstimateErrorBody](amazon_billing_and_cost_management/errors/update_bill_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillScenario

> Source: [BillScenario](amazon_billing_and_cost_management/apis/bill_scenario.py)

<details>
<summary><code>def create_bill_scenario(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBillScenarioErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new bill scenario to model potential changes to Amazon Web Services usage and costs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario.with_raw_response.create_bill_scenario(
    XAmzTargetAwsCostExplorerServiceBillScenarioApi.AWSBCM_PRICING_CALCULATOR_CREATE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillScenarioErrorBody
```

**Async**

```python
result = await async_client.bill_scenario.with_raw_response.create_bill_scenario(
    XAmzTargetAwsCostExplorerServiceBillScenarioApi.AWSBCM_PRICING_CALCULATOR_CREATE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillScenarioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateBillScenarioErrorBody](amazon_billing_and_cost_management/errors/create_bill_scenario_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBillScenarioErrorBody](amazon_billing_and_cost_management/errors/create_bill_scenario_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_bill_scenario(x_amz_target: XAmzTargetDeleteBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBillScenarioErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing bill scenario.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario.with_raw_response.delete_bill_scenario(
    XAmzTargetDeleteBillScenario.AWSBCM_PRICING_CALCULATOR_DELETE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillScenarioErrorBody
```

**Async**

```python
result = await async_client.bill_scenario.with_raw_response.delete_bill_scenario(
    XAmzTargetDeleteBillScenario.AWSBCM_PRICING_CALCULATOR_DELETE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillScenarioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBillScenarioOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_bill_scenario.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteBillScenarioErrorBody](amazon_billing_and_cost_management/errors/delete_bill_scenario_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBillScenarioErrorBody](amazon_billing_and_cost_management/errors/delete_bill_scenario_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bill_scenario(x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBillScenarioErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details of a specific bill scenario.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario.with_raw_response.get_bill_scenario(
    XAmzTargetGetBillScenario.AWSBCM_PRICING_CALCULATOR_GET_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillScenarioErrorBody
```

**Async**

```python
result = await async_client.bill_scenario.with_raw_response.get_bill_scenario(
    XAmzTargetGetBillScenario.AWSBCM_PRICING_CALCULATOR_GET_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillScenarioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBillScenarioOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_bill_scenario.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetBillScenarioErrorBody](amazon_billing_and_cost_management/errors/get_bill_scenario_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBillScenarioErrorBody](amazon_billing_and_cost_management/errors/get_bill_scenario_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_scenarios(x_amz_target: XAmzTargetListBillScenariosOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillScenariosErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all bill scenarios for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario.with_raw_response.list_bill_scenarios(
    XAmzTargetListBillScenarios.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIOS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenariosErrorBody
```

**Async**

```python
result = await async_client.bill_scenario.with_raw_response.list_bill_scenarios(
    XAmzTargetListBillScenarios.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIOS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenariosErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillScenariosOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenarios.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillScenariosErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenarios_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillScenariosErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenarios_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_bill_scenario(x_amz_target: XAmzTargetUpdateBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBillScenarioErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing bill scenario.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario.with_raw_response.update_bill_scenario(
    XAmzTargetUpdateBillScenario.AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillScenarioErrorBody
```

**Async**

```python
result = await async_client.bill_scenario.with_raw_response.update_bill_scenario(
    XAmzTargetUpdateBillScenario.AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_SCENARIO
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillScenarioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBillScenarioOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_bill_scenario.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBillScenarioErrorBody](amazon_billing_and_cost_management/errors/update_bill_scenario_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBillScenarioErrorBody](amazon_billing_and_cost_management/errors/update_bill_scenario_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillScenarioCommitmentModification

> Source: [BillScenarioCommitmentModification](amazon_billing_and_cost_management/apis/bill_scenario_commitment_modification.py)

<details>
<summary><code>def batch_create_bill_scenario_commitment_modification(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchCreateBillScenarioCommitmentModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Compute Savings Plans, EC2 Instance Savings Plans, or EC2 Reserved Instances commitments that you want to model in a Bill Scenario. The BatchCreateBillScenarioCommitmentModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateBillScenarioCommitmentModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_commitment_modification.with_raw_response.batch_create_bill_scenario_commitment_modification(
    XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateBillScenarioCommitmentModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_commitment_modification.with_raw_response.batch_create_bill_scenario_commitment_modification(
    XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateBillScenarioCommitmentModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_commitment_modification_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchCreateBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_create_bill_scenario_commitment_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchCreateBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_create_bill_scenario_commitment_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_bill_scenario_commitment_modification(x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteBillScenarioCommitmentModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete commitment that you have created in a Bill Scenario. You can only delete a commitment that you had added and cannot model deletion (or removal) of a existing commitment. If you want model deletion of an existing commitment, see the negate BillScenarioCommitmentModificationAction of BatchCreateBillScenarioCommitmentModification operation. The BatchDeleteBillScenarioCommitmentModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:DeleteBillScenarioCommitmentModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_commitment_modification.with_raw_response.batch_delete_bill_scenario_commitment_modification(
    XAmzTargetBatchDeleteBillScenarioCommitmentModification.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteBillScenarioCommitmentModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_commitment_modification.with_raw_response.batch_delete_bill_scenario_commitment_modification(
    XAmzTargetBatchDeleteBillScenarioCommitmentModification.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteBillScenarioCommitmentModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_bill_scenario_commitment_modification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchDeleteBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_commitment_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_commitment_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_bill_scenario_commitment_modification(x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchUpdateBillScenarioCommitmentModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a newly added or existing commitment. You can update the commitment group based on a commitment ID and a Bill scenario ID. The BatchUpdateBillScenarioCommitmentModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:UpdateBillScenarioCommitmentModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_commitment_modification.with_raw_response.batch_update_bill_scenario_commitment_modification(
    XAmzTargetBatchUpdateBillScenarioCommitmentModification.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateBillScenarioCommitmentModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_commitment_modification.with_raw_response.batch_update_bill_scenario_commitment_modification(
    XAmzTargetBatchUpdateBillScenarioCommitmentModification.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_COMMITMENT_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateBillScenarioCommitmentModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_bill_scenario_commitment_modification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchUpdateBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_update_bill_scenario_commitment_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchUpdateBillScenarioCommitmentModificationErrorBody](amazon_billing_and_cost_management/errors/batch_update_bill_scenario_commitment_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_scenario_commitment_modifications(x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillScenarioCommitmentModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the commitment modifications associated with a bill scenario.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_commitment_modification.with_raw_response.list_bill_scenario_commitment_modifications(
    XAmzTargetListBillScenarioCommitmentModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_COMMITMENT_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenarioCommitmentModificationsErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_commitment_modification.with_raw_response.list_bill_scenario_commitment_modifications(
    XAmzTargetListBillScenarioCommitmentModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_COMMITMENT_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenarioCommitmentModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillScenarioCommitmentModificationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenario_commitment_modifications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillScenarioCommitmentModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenario_commitment_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillScenarioCommitmentModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenario_commitment_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillScenarioUsageModification

> Source: [BillScenarioUsageModification](amazon_billing_and_cost_management/apis/bill_scenario_usage_modification.py)

<details>
<summary><code>def batch_create_bill_scenario_usage_modification(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchCreateBillScenarioUsageModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Amazon Web Services service usage that you want to model in a Bill Scenario. The BatchCreateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateBillScenarioUsageModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_usage_modification.with_raw_response.batch_create_bill_scenario_usage_modification(
    XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateBillScenarioUsageModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_usage_modification.with_raw_response.batch_create_bill_scenario_usage_modification(
    XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateBillScenarioUsageModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_usage_modification_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchCreateBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_create_bill_scenario_usage_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchCreateBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_create_bill_scenario_usage_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_bill_scenario_usage_modification(x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteBillScenarioUsageModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete usage that you have created in a Bill Scenario. You can only delete usage that you had added and cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see BatchUpdateBillScenarioUsageModification. The BatchDeleteBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:DeleteBillScenarioUsageModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_usage_modification.with_raw_response.batch_delete_bill_scenario_usage_modification(
    XAmzTargetBatchDeleteBillScenarioUsageModification.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteBillScenarioUsageModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_usage_modification.with_raw_response.batch_delete_bill_scenario_usage_modification(
    XAmzTargetBatchDeleteBillScenarioUsageModification.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteBillScenarioUsageModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_bill_scenario_usage_modification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchDeleteBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_usage_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_usage_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_bill_scenario_usage_modification(x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchUpdateBillScenarioUsageModificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a newly added or existing usage lines. You can update the usage amounts, usage hour, and usage group based on a usage ID and a Bill scenario ID. The BatchUpdateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:UpdateBillScenarioUsageModification in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_usage_modification.with_raw_response.batch_update_bill_scenario_usage_modification(
    XAmzTargetBatchUpdateBillScenarioUsageModification.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateBillScenarioUsageModificationErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_usage_modification.with_raw_response.batch_update_bill_scenario_usage_modification(
    XAmzTargetBatchUpdateBillScenarioUsageModification.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_USAGE_MODIFICATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateBillScenarioUsageModificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_bill_scenario_usage_modification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchUpdateBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_update_bill_scenario_usage_modification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchUpdateBillScenarioUsageModificationErrorBody](amazon_billing_and_cost_management/errors/batch_update_bill_scenario_usage_modification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_scenario_usage_modifications(x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillScenarioUsageModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the usage modifications associated with a bill scenario.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.bill_scenario_usage_modification.with_raw_response.list_bill_scenario_usage_modifications(
    XAmzTargetListBillScenarioUsageModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_USAGE_MODIFICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenarioUsageModificationsErrorBody
```

**Async**

```python
result = await async_client.bill_scenario_usage_modification.with_raw_response.list_bill_scenario_usage_modifications(
    XAmzTargetListBillScenarioUsageModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_USAGE_MODIFICATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillScenarioUsageModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillScenarioUsageModificationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenario_usage_modifications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillScenarioUsageModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenario_usage_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillScenarioUsageModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_scenario_usage_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BillingView

> Source: [BillingView](amazon_billing_and_cost_management/apis/billing_view.py)

<details>
<summary><code>def create_billing_view(x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBillingViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a billing view with the specified billing view attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_view.with_raw_response.create_billing_view(
    XAmzTargetAwsCostExplorerServiceBillingViewApi.AWS_BILLING_CREATE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingViewErrorBody
```

**Async**

```python
result = await async_client.billing_view.with_raw_response.create_billing_view(
    XAmzTargetAwsCostExplorerServiceBillingViewApi.AWS_BILLING_CREATE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_billing_view_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateBillingViewErrorBody](amazon_billing_and_cost_management/errors/create_billing_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBillingViewErrorBody](amazon_billing_and_cost_management/errors/create_billing_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_billing_view(x_amz_target: XAmzTargetDeleteBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBillingViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified billing view.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_view.with_raw_response.delete_billing_view(
    XAmzTargetDeleteBillingView.AWS_BILLING_DELETE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingViewErrorBody
```

**Async**

```python
result = await async_client.billing_view.with_raw_response.delete_billing_view(
    XAmzTargetDeleteBillingView.AWS_BILLING_DELETE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBillingViewOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_billing_view.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteBillingViewErrorBody](amazon_billing_and_cost_management/errors/delete_billing_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBillingViewErrorBody](amazon_billing_and_cost_management/errors/delete_billing_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_billing_view(x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBillingViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata associated to the specified billing view ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_view.with_raw_response.get_billing_view(XAmzTargetGetBillingView.AWS_BILLING_GET_BILLING_VIEW)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingViewErrorBody
```

**Async**

```python
result = await async_client.billing_view.with_raw_response.get_billing_view(
    XAmzTargetGetBillingView.AWS_BILLING_GET_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBillingViewOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_billing_view.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetBillingViewErrorBody](amazon_billing_and_cost_management/errors/get_billing_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBillingViewErrorBody](amazon_billing_and_cost_management/errors/get_billing_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_billing_views(x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillingViewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the billing views available for a given time period. Every Amazon Web Services account has a unique PRIMARY billing view that represents the billing data available by default. Accounts that use Billing Conductor also have BILLING_GROUP billing views representing pro forma costs associated with each created billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_view.with_raw_response.list_billing_views(
    XAmzTargetListBillingViews.AWS_BILLING_LIST_BILLING_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingViewsErrorBody
```

**Async**

```python
result = await async_client.billing_view.with_raw_response.list_billing_views(
    XAmzTargetListBillingViews.AWS_BILLING_LIST_BILLING_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingViewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillingViewsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_billing_views.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillingViewsErrorBody](amazon_billing_and_cost_management/errors/list_billing_views_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillingViewsErrorBody](amazon_billing_and_cost_management/errors/list_billing_views_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_billing_view(x_amz_target: XAmzTargetUpdateBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBillingViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An API to update the attributes of the billing view.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.billing_view.with_raw_response.update_billing_view(
    XAmzTargetUpdateBillingView.AWS_BILLING_UPDATE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingViewErrorBody
```

**Async**

```python
result = await async_client.billing_view.with_raw_response.update_billing_view(
    XAmzTargetUpdateBillingView.AWS_BILLING_UPDATE_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBillingViewOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_billing_view.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBillingViewErrorBody](amazon_billing_and_cost_management/errors/update_billing_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBillingViewErrorBody](amazon_billing_and_cost_management/errors/update_billing_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BudgetActions

> Source: [BudgetActions](amazon_billing_and_cost_management/apis/budget_actions.py)

<details>
<summary><code>def create_budget_action(x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBudgetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a budget action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.create_budget_action(
    XAmzTargetAwsCostExplorerServiceBudgetActionsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBudgetActionErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.create_budget_action(
    XAmzTargetAwsCostExplorerServiceBudgetActionsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBudgetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_budget_actions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateBudgetActionErrorBody](amazon_billing_and_cost_management/errors/create_budget_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBudgetActionErrorBody](amazon_billing_and_cost_management/errors/create_budget_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 405, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_budget_action(x_amz_target: XAmzTargetDeleteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBudgetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a budget action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.delete_budget_action(
    XAmzTargetDeleteBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBudgetActionErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.delete_budget_action(
    XAmzTargetDeleteBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBudgetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBudgetActionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_budget_action.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteBudgetActionErrorBody](amazon_billing_and_cost_management/errors/delete_budget_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBudgetActionErrorBody](amazon_billing_and_cost_management/errors/delete_budget_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 423, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_action(x_amz_target: XAmzTargetDescribeBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a budget action detail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.describe_budget_action(
    XAmzTargetDescribeBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.describe_budget_action(
    XAmzTargetDescribeBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetActionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_action.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetActionErrorBody](amazon_billing_and_cost_management/errors/describe_budget_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetActionErrorBody](amazon_billing_and_cost_management/errors/describe_budget_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_actions_for_account(x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetActionsForAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all of the budget actions for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.describe_budget_actions_for_account(
    XAmzTargetDescribeBudgetActionsForAccount.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionsForAccountErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.describe_budget_actions_for_account(
    XAmzTargetDescribeBudgetActionsForAccount.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionsForAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetActionsForAccountOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_actions_for_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetActionsForAccountErrorBody](amazon_billing_and_cost_management/errors/describe_budget_actions_for_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetActionsForAccountErrorBody](amazon_billing_and_cost_management/errors/describe_budget_actions_for_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_actions_for_budget(x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetActionsForBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all of the budget actions for a budget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.describe_budget_actions_for_budget(
    XAmzTargetDescribeBudgetActionsForBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionsForBudgetErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.describe_budget_actions_for_budget(
    XAmzTargetDescribeBudgetActionsForBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTIONS_FOR_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionsForBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetActionsForBudgetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_actions_for_budget.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetActionsForBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_budget_actions_for_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetActionsForBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_budget_actions_for_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_budget_action(x_amz_target: XAmzTargetExecuteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteBudgetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes a budget action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.execute_budget_action(
    XAmzTargetExecuteBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_EXECUTE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteBudgetActionErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.execute_budget_action(
    XAmzTargetExecuteBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_EXECUTE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteBudgetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteBudgetActionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_execute_budget_action.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ExecuteBudgetActionErrorBody](amazon_billing_and_cost_management/errors/execute_budget_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteBudgetActionErrorBody](amazon_billing_and_cost_management/errors/execute_budget_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 423, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_budget_action(x_amz_target: XAmzTargetUpdateBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBudgetActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a budget action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budget_actions.with_raw_response.update_budget_action(
    XAmzTargetUpdateBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBudgetActionErrorBody
```

**Async**

```python
result = await async_client.budget_actions.with_raw_response.update_budget_action(
    XAmzTargetUpdateBudgetAction.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET_ACTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBudgetActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBudgetActionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_budget_action.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBudgetActionErrorBody](amazon_billing_and_cost_management/errors/update_budget_action_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBudgetActionErrorBody](amazon_billing_and_cost_management/errors/update_budget_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 423, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Budgets

> Source: [Budgets](amazon_billing_and_cost_management/apis/budgets.py)

<details>
<summary><code>def create_budget(x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a budget and, if included, notifications and subscribers. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your use case. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budgets.with_raw_response.create_budget(
    XAmzTargetAwsCostExplorerServiceBudgetsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBudgetErrorBody
```

**Async**

```python
result = await async_client.budgets.with_raw_response.create_budget(
    XAmzTargetAwsCostExplorerServiceBudgetsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_budgets_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateBudgetErrorBody](amazon_billing_and_cost_management/errors/create_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBudgetErrorBody](amazon_billing_and_cost_management/errors/create_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 405, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_budget(x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a budget. You can delete your budget at any time. Deleting a budget also deletes the notifications and subscribers that are associated with that budget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budgets.with_raw_response.delete_budget(XAmzTargetDeleteBudget.AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBudgetErrorBody
```

**Async**

```python
result = await async_client.budgets.with_raw_response.delete_budget(
    XAmzTargetDeleteBudget.AWS_BUDGET_SERVICE_GATEWAY_DELETE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBudgetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_budget.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteBudgetErrorBody](amazon_billing_and_cost_management/errors/delete_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBudgetErrorBody](amazon_billing_and_cost_management/errors/delete_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget(x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a budget. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budgets.with_raw_response.describe_budget(
    XAmzTargetDescribeBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetErrorBody
```

**Async**

```python
result = await async_client.budgets.with_raw_response.describe_budget(
    XAmzTargetDescribeBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budgets(x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the budgets that are associated with an account. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budgets.with_raw_response.describe_budgets(
    XAmzTargetDescribeBudgets.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetsErrorBody
```

**Async**

```python
result = await async_client.budgets.with_raw_response.describe_budgets(
    XAmzTargetDescribeBudgets.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budgets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetsErrorBody](amazon_billing_and_cost_management/errors/describe_budgets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetsErrorBody](amazon_billing_and_cost_management/errors/describe_budgets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_budget(x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a budget. You can change every part of a budget except for the budgetName and the calculatedSpend. When you modify a budget, the calculatedSpend drops to zero until Amazon Web Services has new usage data to use for forecasting. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your case. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.budgets.with_raw_response.update_budget(XAmzTargetUpdateBudget.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBudgetErrorBody
```

**Async**

```python
result = await async_client.budgets.with_raw_response.update_budget(
    XAmzTargetUpdateBudget.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBudgetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_budget.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBudgetErrorBody](amazon_billing_and_cost_management/errors/update_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBudgetErrorBody](amazon_billing_and_cost_management/errors/update_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Contract

> Source: [Contract](amazon_billing_and_cost_management/apis/contract.py)

<details>
<summary><code>def associate_contract(x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateContractErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web Services. This operation associates a private pricing contract with the caller's Amazon Web Services account. The caller must be a payer (management) account listed on the contract. This operation is idempotent, so retrying a request that already succeeded is safe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contract.with_raw_response.associate_contract(
    XAmzTargetAwsCostExplorerServiceContractApi.AWS_BILLING_ASSOCIATE_CONTRACT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateContractErrorBody
```

**Async**

```python
result = await async_client.contract.with_raw_response.associate_contract(
    XAmzTargetAwsCostExplorerServiceContractApi.AWS_BILLING_ASSOCIATE_CONTRACT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateContractErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceContractApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_contract_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [AssociateContractErrorBody](amazon_billing_and_cost_management/errors/associate_contract_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateContractErrorBody](amazon_billing_and_cost_management/errors/associate_contract_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_contract(x_amz_target: XAmzTargetDisassociateContractOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateContractErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a private pricing contract and your Amazon Web Services account. The account must have been associated with the contract previously. This operation is idempotent, so retrying is safe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contract.with_raw_response.disassociate_contract(
    XAmzTargetDisassociateContract.AWS_BILLING_DISASSOCIATE_CONTRACT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateContractErrorBody
```

**Async**

```python
result = await async_client.contract.with_raw_response.disassociate_contract(
    XAmzTargetDisassociateContract.AWS_BILLING_DISASSOCIATE_CONTRACT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateContractErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateContractOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_disassociate_contract.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DisassociateContractErrorBody](amazon_billing_and_cost_management/errors/disassociate_contract_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateContractErrorBody](amazon_billing_and_cost_management/errors/disassociate_contract_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contracts(x_amz_target: XAmzTargetListContractsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContractsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of. This operation is read-only and paginated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contract.with_raw_response.list_contracts(XAmzTargetListContracts.AWS_BILLING_LIST_CONTRACTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractsErrorBody
```

**Async**

```python
result = await async_client.contract.with_raw_response.list_contracts(
    XAmzTargetListContracts.AWS_BILLING_LIST_CONTRACTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContractsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_contracts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListContractsErrorBody](amazon_billing_and_cost_management/errors/list_contracts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContractsErrorBody](amazon_billing_and_cost_management/errors/list_contracts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContractualInvestmentAttestation

> Source: [ContractualInvestmentAttestation](amazon_billing_and_cost_management/apis/contractual_investment_attestation.py)

<details>
<summary><code>def cancel_contractual_investment_attestation(x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelContractualInvestmentAttestationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can cancel an attestation only while it is still pending (its isCancellable value is true).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contractual_investment_attestation.with_raw_response.cancel_contractual_investment_attestation(
    XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApi.AWS_BILLING_CANCEL_CONTRACTUAL_INVESTMENT_ATTESTATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelContractualInvestmentAttestationErrorBody
```

**Async**

```python
result = await async_client.contractual_investment_attestation.with_raw_response.cancel_contractual_investment_attestation(
    XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApi.AWS_BILLING_CANCEL_CONTRACTUAL_INVESTMENT_ATTESTATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelContractualInvestmentAttestationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_contractual_investment_attestation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CancelContractualInvestmentAttestationErrorBody](amazon_billing_and_cost_management/errors/cancel_contractual_investment_attestation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelContractualInvestmentAttestationErrorBody](amazon_billing_and_cost_management/errors/cancel_contractual_investment_attestation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_contractual_investment_attestation(x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateContractualInvestmentAttestationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an attestation that claims an investment award for a completed milestone or outcome within a private pricing contract. Supply a clientToken to make the request idempotent so a safe retry does not create a duplicate attestation. This operation starts an asynchronous review and returns an attestationId while the attestation is pending.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contractual_investment_attestation.with_raw_response.create_contractual_investment_attestation(
    XAmzTargetCreateContractualInvestmentAttestation.AWS_BILLING_CREATE_CONTRACTUAL_INVESTMENT_ATTESTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContractualInvestmentAttestationErrorBody
```

**Async**

```python
result = await async_client.contractual_investment_attestation.with_raw_response.create_contractual_investment_attestation(
    XAmzTargetCreateContractualInvestmentAttestation.AWS_BILLING_CREATE_CONTRACTUAL_INVESTMENT_ATTESTATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateContractualInvestmentAttestationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateContractualInvestmentAttestationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_create_contractual_investment_attestation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateContractualInvestmentAttestationErrorBody](amazon_billing_and_cost_management/errors/create_contractual_investment_attestation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateContractualInvestmentAttestationErrorBody](amazon_billing_and_cost_management/errors/create_contractual_investment_attestation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contractual_investment_attestations(x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContractualInvestmentAttestationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the investment attestations submitted under a specific private pricing contract. Use this operation to track attestation status, including the terminal statuses DISBURSED, REJECTED, and CANCELLED. This operation is read-only and paginated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.contractual_investment_attestation.with_raw_response.list_contractual_investment_attestations(
    XAmzTargetListContractualInvestmentAttestations.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_ATTESTATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentAttestationsErrorBody
```

**Async**

```python
result = await async_client.contractual_investment_attestation.with_raw_response.list_contractual_investment_attestations(
    XAmzTargetListContractualInvestmentAttestations.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_ATTESTATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentAttestationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContractualInvestmentAttestationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investment_attestations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListContractualInvestmentAttestationsErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investment_attestations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContractualInvestmentAttestationsErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investment_attestations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CostAndUsage

> Source: [CostAndUsage](amazon_billing_and_cost_management/apis/cost_and_usage.py)

<details>
<summary><code>def get_cost_and_usage(x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostAndUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that you want the request to return. For example, you can specify BlendedCosts or UsageQuantity. You can also filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization in Organizations have access to all member accounts. For information about filter limitations, see Quotas and restrictions in the Billing and Cost Management User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_and_usage.with_raw_response.get_cost_and_usage(
    XAmzTargetAwsCostExplorerServiceCostAndUsageApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageErrorBody
```

**Async**

```python
result = await async_client.cost_and_usage.with_raw_response.get_cost_and_usage(
    XAmzTargetAwsCostExplorerServiceCostAndUsageApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_cost_and_usage_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostAndUsageErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostAndUsageErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cost_and_usage_with_resources(x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostAndUsageWithResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves cost and usage metrics with resources for your account. You can specify which cost and usage-related metric, such as BlendedCosts or UsageQuantity, that you want the request to return. You can also filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization in Organizations have access to all member accounts. Hourly granularity is only available for EC2-Instances (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity. This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For information about how to access the Settings page, see Controlling Access for Cost Explorer in the Billing and Cost Management User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_and_usage.with_raw_response.get_cost_and_usage_with_resources(
    XAmzTargetGetCostAndUsageWithResources.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_WITH_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageWithResourcesErrorBody
```

**Async**

```python
result = await async_client.cost_and_usage.with_raw_response.get_cost_and_usage_with_resources(
    XAmzTargetGetCostAndUsageWithResources.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_WITH_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageWithResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCostAndUsageWithResourcesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_and_usage_with_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostAndUsageWithResourcesErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_with_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostAndUsageWithResourcesErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_with_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dimension_values(x_amz_target: XAmzTargetGetDimensionValuesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDimensionValuesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves all available filter values for a specified filter over a period of time. You can search the dimension values for an arbitrary string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_and_usage.with_raw_response.get_dimension_values(
    XAmzTargetGetDimensionValues.AWS_INSIGHTS_INDEX_SERVICE_GET_DIMENSION_VALUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDimensionValuesErrorBody
```

**Async**

```python
result = await async_client.cost_and_usage.with_raw_response.get_dimension_values(
    XAmzTargetGetDimensionValues.AWS_INSIGHTS_INDEX_SERVICE_GET_DIMENSION_VALUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDimensionValuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDimensionValuesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_dimension_values.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetDimensionValuesErrorBody](amazon_billing_and_cost_management/errors/get_dimension_values_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDimensionValuesErrorBody](amazon_billing_and_cost_management/errors/get_dimension_values_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CostCategories

> Source: [CostCategories](amazon_billing_and_cost_management/apis/cost_categories.py)

<details>
<summary><code>def create_cost_category_definition(x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCostCategoryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cost category with the requested name and rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_categories.with_raw_response.create_cost_category_definition(
    XAmzTargetCreateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_CREATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCostCategoryDefinitionErrorBody
```

**Async**

```python
result = await async_client.cost_categories.with_raw_response.create_cost_category_definition(
    XAmzTargetCreateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_CREATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCostCategoryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCostCategoryDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_create_cost_category_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/create_cost_category_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/create_cost_category_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cost_categories(x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostCategoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an array of cost category names and values incurred cost. If some cost category names and values are not associated with any cost, they will not be returned by this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_categories.with_raw_response.get_cost_categories(
    XAmzTargetAwsCostExplorerServiceCostCategoriesApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_CATEGORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostCategoriesErrorBody
```

**Async**

```python
result = await async_client.cost_categories.with_raw_response.get_cost_categories(
    XAmzTargetAwsCostExplorerServiceCostCategoriesApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_CATEGORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostCategoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_cost_categories_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostCategoriesErrorBody](amazon_billing_and_cost_management/errors/get_cost_categories_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostCategoriesErrorBody](amazon_billing_and_cost_management/errors/get_cost_categories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cost_category_definitions(x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCostCategoryDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_categories.with_raw_response.list_cost_category_definitions(
    XAmzTargetListCostCategoryDefinitions.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryDefinitionsErrorBody
```

**Async**

```python
result = await async_client.cost_categories.with_raw_response.list_cost_category_definitions(
    XAmzTargetListCostCategoryDefinitions.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCostCategoryDefinitionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCostCategoryDefinitionsErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCostCategoryDefinitionsErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CostCategoryDefinition

> Source: [CostCategoryDefinition](amazon_billing_and_cost_management/apis/cost_category_definition.py)

<details>
<summary><code>def create_cost_category_definition2(x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCostCategoryDefinition2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new cost category with the requested name and rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_category_definition.with_raw_response.create_cost_category_definition2(
    XAmzTargetCreateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_CREATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCostCategoryDefinition2ErrorBody
```

**Async**

```python
result = await async_client.cost_category_definition.with_raw_response.create_cost_category_definition2(
    XAmzTargetCreateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_CREATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCostCategoryDefinition2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCostCategoryDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_create_cost_category_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateCostCategoryDefinition2ErrorBody](amazon_billing_and_cost_management/errors/create_cost_category_definition2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCostCategoryDefinition2ErrorBody](amazon_billing_and_cost_management/errors/create_cost_category_definition2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cost_category_definition(x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCostCategoryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost category.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_category_definition.with_raw_response.delete_cost_category_definition(
    XAmzTargetDeleteCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_DELETE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCostCategoryDefinitionErrorBody
```

**Async**

```python
result = await async_client.cost_category_definition.with_raw_response.delete_cost_category_definition(
    XAmzTargetDeleteCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_DELETE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCostCategoryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCostCategoryDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_cost_category_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/delete_cost_category_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/delete_cost_category_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_cost_category_definition(x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCostCategoryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category that's defined in the account. You have the option to use EffectiveOn to return a cost category that's active on a specific date. If there's no EffectiveOn specified, you see a Cost Category that's effective on the current date. If cost category is still effective, EffectiveEnd is omitted in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_category_definition.with_raw_response.describe_cost_category_definition(
    XAmzTargetDescribeCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_DESCRIBE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCostCategoryDefinitionErrorBody
```

**Async**

```python
result = await async_client.cost_category_definition.with_raw_response.describe_cost_category_definition(
    XAmzTargetDescribeCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_DESCRIBE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCostCategoryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeCostCategoryDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_cost_category_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/describe_cost_category_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/describe_cost_category_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cost_category_definitions2(x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCostCategoryDefinitions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_category_definition.with_raw_response.list_cost_category_definitions2(
    XAmzTargetListCostCategoryDefinitions.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryDefinitions2ErrorBody
```

**Async**

```python
result = await async_client.cost_category_definition.with_raw_response.list_cost_category_definitions2(
    XAmzTargetListCostCategoryDefinitions.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryDefinitions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCostCategoryDefinitionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCostCategoryDefinitions2ErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_definitions2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCostCategoryDefinitions2ErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_definitions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cost_category_definition(x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCostCategoryDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing cost category. Changes made to the cost category rules will be used to categorize the current month’s expenses and future expenses. This won’t change categorization for the previous months.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.cost_category_definition.with_raw_response.update_cost_category_definition(
    XAmzTargetUpdateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCostCategoryDefinitionErrorBody
```

**Async**

```python
result = await async_client.cost_category_definition.with_raw_response.update_cost_category_definition(
    XAmzTargetUpdateCostCategoryDefinition.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_CATEGORY_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCostCategoryDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCostCategoryDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_cost_category_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/update_cost_category_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCostCategoryDefinitionErrorBody](amazon_billing_and_cost_management/errors/update_cost_category_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Dashboard

> Source: [Dashboard](amazon_billing_and_cost_management/apis/dashboard.py)

<details>
<summary><code>def create_dashboard(x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom widgets or use predefined widgets, arranging them in your preferred layout.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.create_dashboard(
    XAmzTargetAwsCostExplorerServiceDashboardApi.AWSBCM_DASHBOARDS_SERVICE_CREATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.create_dashboard(
    XAmzTargetAwsCostExplorerServiceDashboardApi.AWSBCM_DASHBOARDS_SERVICE_CREATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceDashboardApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_dashboard_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateDashboardErrorBody](amazon_billing_and_cost_management/errors/create_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDashboardErrorBody](amazon_billing_and_cost_management/errors/create_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dashboard(x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified dashboard. This action cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.delete_dashboard(
    XAmzTargetDeleteDashboard.AWSBCM_DASHBOARDS_SERVICE_DELETE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.delete_dashboard(
    XAmzTargetDeleteDashboard.AWSBCM_DASHBOARDS_SERVICE_DELETE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDashboardOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteDashboardErrorBody](amazon_billing_and_cost_management/errors/delete_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDashboardErrorBody](amazon_billing_and_cost_management/errors/delete_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dashboard(x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.get_dashboard(
    XAmzTargetGetDashboard.AWSBCM_DASHBOARDS_SERVICE_GET_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.get_dashboard(
    XAmzTargetGetDashboard.AWSBCM_DASHBOARDS_SERVICE_GET_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDashboardOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetDashboardErrorBody](amazon_billing_and_cost_management/errors/get_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDashboardErrorBody](amazon_billing_and_cost_management/errors/get_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dashboards(x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDashboardsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all dashboards in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.AWSBCM_DASHBOARDS_SERVICE_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.list_dashboards(
    XAmzTargetListDashboards.AWSBCM_DASHBOARDS_SERVICE_LIST_DASHBOARDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDashboardsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDashboardsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_dashboards.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListDashboardsErrorBody](amazon_billing_and_cost_management/errors/list_dashboards_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDashboardsErrorBody](amazon_billing_and_cost_management/errors/list_dashboards_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dashboard(x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDashboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing dashboard's properties, including its name, description, and widget configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.dashboard.with_raw_response.update_dashboard(
    XAmzTargetUpdateDashboard.AWSBCM_DASHBOARDS_SERVICE_UPDATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDashboardErrorBody
```

**Async**

```python
result = await async_client.dashboard.with_raw_response.update_dashboard(
    XAmzTargetUpdateDashboard.AWSBCM_DASHBOARDS_SERVICE_UPDATE_DASHBOARD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDashboardOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_dashboard.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateDashboardErrorBody](amazon_billing_and_cost_management/errors/update_dashboard_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDashboardErrorBody](amazon_billing_and_cost_management/errors/update_dashboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExportApi

> Source: [ExportApi](amazon_billing_and_cost_management/apis/export_api.py)

<details>
<summary><code>def create_export(x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data export and specifies the data query, the delivery preference, and any optional resource tags. A DataQuery consists of both a QueryStatement and TableConfigurations. The QueryStatement is an SQL statement. Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is supported, see Data query. To view the available tables and columns, see the Data Exports table dictionary. The TableConfigurations is a collection of specified TableProperties for the table being queried in the QueryStatement. TableProperties are additional configurations you can provide to change the data and schema of a table. Each table can have different TableProperties. However, tables are not required to have any TableProperties. Each table property has a default value that it assumes if not specified. For more information on table configurations, see Data query. To view the table properties available for each table, see the Data Exports table dictionary or use the ListTables API to get a response of all tables and their available properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_api.with_raw_response.create_export(
    XAmzTargetAwsCostExplorerServiceExportApi.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_CREATE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExportErrorBody
```

**Async**

```python
result = await async_client.export_api.with_raw_response.create_export(
    XAmzTargetAwsCostExplorerServiceExportApi.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_CREATE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceExportApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_export_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateExportErrorBody](amazon_billing_and_cost_management/errors/create_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateExportErrorBody](amazon_billing_and_cost_management/errors/create_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_export(x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing data export.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_api.with_raw_response.delete_export(
    XAmzTargetDeleteExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_DELETE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExportErrorBody
```

**Async**

```python
result = await async_client.export_api.with_raw_response.delete_export(
    XAmzTargetDeleteExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_DELETE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteExportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_export.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteExportErrorBody](amazon_billing_and_cost_management/errors/delete_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteExportErrorBody](amazon_billing_and_cost_management/errors/delete_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_export(x_amz_target: XAmzTargetGetExportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Views the definition of an existing data export.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_api.with_raw_response.get_export(
    XAmzTargetGetExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportErrorBody
```

**Async**

```python
result = await async_client.export_api.with_raw_response.get_export(
    XAmzTargetGetExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetExportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_export.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetExportErrorBody](amazon_billing_and_cost_management/errors/get_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetExportErrorBody](amazon_billing_and_cost_management/errors/get_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_exports(x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all data export definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_api.with_raw_response.list_exports(
    XAmzTargetListExports.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportsErrorBody
```

**Async**

```python
result = await async_client.export_api.with_raw_response.list_exports(
    XAmzTargetListExports.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExportsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_exports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListExportsErrorBody](amazon_billing_and_cost_management/errors/list_exports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExportsErrorBody](amazon_billing_and_cost_management/errors/list_exports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_export(x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing data export by overwriting all export parameters. All export parameters must be provided in the UpdateExport request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.export_api.with_raw_response.update_export(
    XAmzTargetUpdateExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_UPDATE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExportErrorBody
```

**Async**

```python
result = await async_client.export_api.with_raw_response.update_export(
    XAmzTargetUpdateExport.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_UPDATE_EXPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateExportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_export.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateExportErrorBody](amazon_billing_and_cost_management/errors/update_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateExportErrorBody](amazon_billing_and_cost_management/errors/update_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Forecasting

> Source: [Forecasting](amazon_billing_and_cost_management/apis/forecasting.py)

<details>
<summary><code>def get_cost_forecast(x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostForecastErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time period that you select, based on your past costs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.forecasting.with_raw_response.get_cost_forecast(
    XAmzTargetAwsCostExplorerServiceForecastingApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_FORECAST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostForecastErrorBody
```

**Async**

```python
result = await async_client.forecasting.with_raw_response.get_cost_forecast(
    XAmzTargetAwsCostExplorerServiceForecastingApi.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_FORECAST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostForecastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceForecastingApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_forecasting_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostForecastErrorBody](amazon_billing_and_cost_management/errors/get_cost_forecast_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostForecastErrorBody](amazon_billing_and_cost_management/errors/get_cost_forecast_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_usage_forecast(x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUsageForecastErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time period that you select, based on your past usage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.forecasting.with_raw_response.get_usage_forecast(
    XAmzTargetGetUsageForecast.AWS_INSIGHTS_INDEX_SERVICE_GET_USAGE_FORECAST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageForecastErrorBody
```

**Async**

```python
result = await async_client.forecasting.with_raw_response.get_usage_forecast(
    XAmzTargetGetUsageForecast.AWS_INSIGHTS_INDEX_SERVICE_GET_USAGE_FORECAST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageForecastErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUsageForecastOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_usage_forecast.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetUsageForecastErrorBody](amazon_billing_and_cost_management/errors/get_usage_forecast_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUsageForecastErrorBody](amazon_billing_and_cost_management/errors/get_usage_forecast_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InvoiceUnitApi

> Source: [InvoiceUnitApi](amazon_billing_and_cost_management/apis/invoice_unit_api.py)

<details>
<summary><code>def create_invoice_unit(x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateInvoiceUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This creates a new invoice unit with the provided definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invoice_unit_api.with_raw_response.create_invoice_unit(
    XAmzTargetAwsCostExplorerServiceInvoiceUnitApi.INVOICING_CREATE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvoiceUnitErrorBody
```

**Async**

```python
result = await async_client.invoice_unit_api.with_raw_response.create_invoice_unit(
    XAmzTargetAwsCostExplorerServiceInvoiceUnitApi.INVOICING_CREATE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateInvoiceUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_invoice_unit_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/create_invoice_unit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/create_invoice_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_invoice_unit(x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteInvoiceUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This deletes an invoice unit with the provided invoice unit ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invoice_unit_api.with_raw_response.delete_invoice_unit(
    XAmzTargetDeleteInvoiceUnit.INVOICING_DELETE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvoiceUnitErrorBody
```

**Async**

```python
result = await async_client.invoice_unit_api.with_raw_response.delete_invoice_unit(
    XAmzTargetDeleteInvoiceUnit.INVOICING_DELETE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteInvoiceUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInvoiceUnitOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_invoice_unit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/delete_invoice_unit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/delete_invoice_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_invoice_unit(x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInvoiceUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This retrieves the invoice unit definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invoice_unit_api.with_raw_response.get_invoice_unit(XAmzTargetGetInvoiceUnit.INVOICING_GET_INVOICE_UNIT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvoiceUnitErrorBody
```

**Async**

```python
result = await async_client.invoice_unit_api.with_raw_response.get_invoice_unit(
    XAmzTargetGetInvoiceUnit.INVOICING_GET_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvoiceUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInvoiceUnitOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_invoice_unit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/get_invoice_unit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/get_invoice_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_invoice_units(x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInvoiceUnitsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This fetches a list of all invoice unit definitions for a given account, as of the provided AsOf date.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invoice_unit_api.with_raw_response.list_invoice_units(
    XAmzTargetListInvoiceUnits.INVOICING_LIST_INVOICE_UNITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvoiceUnitsErrorBody
```

**Async**

```python
result = await async_client.invoice_unit_api.with_raw_response.list_invoice_units(
    XAmzTargetListInvoiceUnits.INVOICING_LIST_INVOICE_UNITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvoiceUnitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInvoiceUnitsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_invoice_units.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListInvoiceUnitsErrorBody](amazon_billing_and_cost_management/errors/list_invoice_units_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInvoiceUnitsErrorBody](amazon_billing_and_cost_management/errors/list_invoice_units_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_invoice_unit(x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateInvoiceUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest configuration at the end of the month.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.invoice_unit_api.with_raw_response.update_invoice_unit(
    XAmzTargetUpdateInvoiceUnit.INVOICING_UPDATE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInvoiceUnitErrorBody
```

**Async**

```python
result = await async_client.invoice_unit_api.with_raw_response.update_invoice_unit(
    XAmzTargetUpdateInvoiceUnit.INVOICING_UPDATE_INVOICE_UNIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateInvoiceUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInvoiceUnitOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_invoice_unit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/update_invoice_unit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateInvoiceUnitErrorBody](amazon_billing_and_cost_management/errors/update_invoice_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Notifications

> Source: [Notifications](amazon_billing_and_cost_management/apis/notifications.py)

<details>
<summary><code>def create_notification(x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateNotificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a notification. You must create the budget before you create the associated notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notifications.with_raw_response.create_notification(
    XAmzTargetAwsCostExplorerServiceNotificationsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotificationErrorBody
```

**Async**

```python
result = await async_client.notifications.with_raw_response.create_notification(
    XAmzTargetAwsCostExplorerServiceNotificationsApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_notifications_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateNotificationErrorBody](amazon_billing_and_cost_management/errors/create_notification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateNotificationErrorBody](amazon_billing_and_cost_management/errors/create_notification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 405, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_notification(x_amz_target: XAmzTargetDeleteNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteNotificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a notification. Deleting a notification also deletes the subscribers that are associated with the notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notifications.with_raw_response.delete_notification(
    XAmzTargetDeleteNotification.AWS_BUDGET_SERVICE_GATEWAY_DELETE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationErrorBody
```

**Async**

```python
result = await async_client.notifications.with_raw_response.delete_notification(
    XAmzTargetDeleteNotification.AWS_BUDGET_SERVICE_GATEWAY_DELETE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteNotificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_notification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteNotificationErrorBody](amazon_billing_and_cost_management/errors/delete_notification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteNotificationErrorBody](amazon_billing_and_cost_management/errors/delete_notification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_notifications_for_budget(x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeNotificationsForBudgetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the notifications that are associated with a budget.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notifications.with_raw_response.describe_notifications_for_budget(
    XAmzTargetDescribeNotificationsForBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_NOTIFICATIONS_FOR_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationsForBudgetErrorBody
```

**Async**

```python
result = await async_client.notifications.with_raw_response.describe_notifications_for_budget(
    XAmzTargetDescribeNotificationsForBudget.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_NOTIFICATIONS_FOR_BUDGET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeNotificationsForBudgetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeNotificationsForBudgetOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_notifications_for_budget.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeNotificationsForBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_notifications_for_budget_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeNotificationsForBudgetErrorBody](amazon_billing_and_cost_management/errors/describe_notifications_for_budget_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_notification(x_amz_target: XAmzTargetUpdateNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateNotificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notifications.with_raw_response.update_notification(
    XAmzTargetUpdateNotification.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotificationErrorBody
```

**Async**

```python
result = await async_client.notifications.with_raw_response.update_notification(
    XAmzTargetUpdateNotification.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateNotificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_notification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateNotificationErrorBody](amazon_billing_and_cost_management/errors/update_notification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateNotificationErrorBody](amazon_billing_and_cost_management/errors/update_notification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_billing_and_cost_management/apis/operations.py)

<details>
<summary><code>def associate_accounts(*, body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateAccountsOutput, AssociateAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account IDs must be a part of the consolidated billing family during the current month, and not already associated with another billing group. The maximum number of accounts that can be associated in one call is 30.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateAccountsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAccountsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateAccountsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssociateAccountsRequest](amazon_billing_and_cost_management/models/associate_accounts_request.py) \| [AssociateAccountsRequestDict](amazon_billing_and_cost_management/models/associate_accounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[AssociateAccountsOutput](amazon_billing_and_cost_management/models/associate_accounts_output.py), [AssociateAccountsErrorBody](amazon_billing_and_cost_management/errors/associate_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateAccountsOutput](amazon_billing_and_cost_management/models/associate_accounts_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateAccountsErrorBody](amazon_billing_and_cost_management/errors/associate_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_pricing_rules(*, body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociatePricingRulesOutput, AssociatePricingRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Connects an array of PricingRuleArns to a defined PricingPlan. The maximum number PricingRuleArn that can be associated in one call is 30.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePricingRulesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociatePricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePricingRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AssociatePricingRulesRequest](amazon_billing_and_cost_management/models/associate_pricing_rules_request.py) \| [AssociatePricingRulesRequestDict](amazon_billing_and_cost_management/models/associate_pricing_rules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[AssociatePricingRulesOutput](amazon_billing_and_cost_management/models/associate_pricing_rules_output.py), [AssociatePricingRulesErrorBody](amazon_billing_and_cost_management/errors/associate_pricing_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociatePricingRulesOutput](amazon_billing_and_cost_management/models/associate_pricing_rules_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociatePricingRulesErrorBody](amazon_billing_and_cost_management/errors/associate_pricing_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_associate_resources_to_custom_line_item(*, body: BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchAssociateResourcesToCustomLineItemOutput, BatchAssociateResourcesToCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a batch of resources to a percentage custom line item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_associate_resources_to_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateResourcesToCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateResourcesToCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_associate_resources_to_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateResourcesToCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateResourcesToCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchAssociateResourcesToCustomLineItemRequest](amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_request.py) \| [BatchAssociateResourcesToCustomLineItemRequestDict](amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BatchAssociateResourcesToCustomLineItemOutput](amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_output.py), [BatchAssociateResourcesToCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/batch_associate_resources_to_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchAssociateResourcesToCustomLineItemOutput](amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchAssociateResourcesToCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/batch_associate_resources_to_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_tax_registration(*, body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDeleteTaxRegistrationResponse, BatchDeleteTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up to five accounts in one batch. This API operation can't be used to delete your tax registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_delete_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_delete_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDeleteTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchDeleteTaxRegistrationRequest](amazon_billing_and_cost_management/models/batch_delete_tax_registration_request.py) \| [BatchDeleteTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/batch_delete_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BatchDeleteTaxRegistrationResponse](amazon_billing_and_cost_management/models/batch_delete_tax_registration_response.py), [BatchDeleteTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDeleteTaxRegistrationResponse](amazon_billing_and_cost_management/models/batch_delete_tax_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDeleteTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/batch_delete_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_resources_from_custom_line_item(*, body: BatchDisassociateResourcesFromCustomLineItemRequest | BatchDisassociateResourcesFromCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDisassociateResourcesFromCustomLineItemOutput, BatchDisassociateResourcesFromCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a batch of resources from a percentage custom line item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_disassociate_resources_from_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateResourcesFromCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateResourcesFromCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_disassociate_resources_from_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateResourcesFromCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateResourcesFromCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchDisassociateResourcesFromCustomLineItemRequest](amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_request.py) \| [BatchDisassociateResourcesFromCustomLineItemRequestDict](amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BatchDisassociateResourcesFromCustomLineItemOutput](amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_output.py), [BatchDisassociateResourcesFromCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/batch_disassociate_resources_from_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDisassociateResourcesFromCustomLineItemOutput](amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDisassociateResourcesFromCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/batch_disassociate_resources_from_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_invoice_profile(x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetInvoiceProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under the requester management account organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_invoice_profile(
    XAmzTargetBatchGetInvoiceProfile.INVOICING_BATCH_GET_INVOICE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetInvoiceProfileErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_invoice_profile(
    XAmzTargetBatchGetInvoiceProfile.INVOICING_BATCH_GET_INVOICE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetInvoiceProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetInvoiceProfileOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_get_invoice_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchGetInvoiceProfileErrorBody](amazon_billing_and_cost_management/errors/batch_get_invoice_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetInvoiceProfileErrorBody](amazon_billing_and_cost_management/errors/batch_get_invoice_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_tax_exemptions(*, body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetTaxExemptionsResponse, BatchGetTaxExemptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the active tax exemptions for a given list of accounts. The IAM action is tax:GetExemptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_tax_exemptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetTaxExemptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetTaxExemptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_tax_exemptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetTaxExemptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetTaxExemptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetTaxExemptionsRequest](amazon_billing_and_cost_management/models/batch_get_tax_exemptions_request.py) \| [BatchGetTaxExemptionsRequestDict](amazon_billing_and_cost_management/models/batch_get_tax_exemptions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BatchGetTaxExemptionsResponse](amazon_billing_and_cost_management/models/batch_get_tax_exemptions_response.py), [BatchGetTaxExemptionsErrorBody](amazon_billing_and_cost_management/errors/batch_get_tax_exemptions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetTaxExemptionsResponse](amazon_billing_and_cost_management/models/batch_get_tax_exemptions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetTaxExemptionsErrorBody](amazon_billing_and_cost_management/errors/batch_get_tax_exemptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_put_tax_registration(*, body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchPutTaxRegistrationResponse, BatchPutTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to delete the pending TRN first. To call this API operation for specific countries, see the following country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the tax registration process in the Payment preferences page in the Billing and Cost Management console. After your TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created through Organizations, you can call this API operation when you don't have a billing address. Colombia You can provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT document, you do not need to provide address and legal name. These will be populated based on your document. Geo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_put_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_put_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchPutTaxRegistrationRequest](amazon_billing_and_cost_management/models/batch_put_tax_registration_request.py) \| [BatchPutTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/batch_put_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BatchPutTaxRegistrationResponse](amazon_billing_and_cost_management/models/batch_put_tax_registration_response.py), [BatchPutTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/batch_put_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchPutTaxRegistrationResponse](amazon_billing_and_cost_management/models/batch_put_tax_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchPutTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/batch_put_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_billing_group(*, x_amzn_client_token: str | None = None, body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateBillingGroupOutput, CreateBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based off of the predefined pricing plan computation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CreateBillingGroupRequest](amazon_billing_and_cost_management/models/create_billing_group_request.py) \| [CreateBillingGroupRequestDict](amazon_billing_and_cost_management/models/create_billing_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[CreateBillingGroupOutput](amazon_billing_and_cost_management/models/create_billing_group_output.py), [CreateBillingGroupErrorBody](amazon_billing_and_cost_management/errors/create_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateBillingGroupOutput](amazon_billing_and_cost_management/models/create_billing_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateBillingGroupErrorBody](amazon_billing_and_cost_management/errors/create_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_line_item(*, x_amzn_client_token: str | None = None, body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCustomLineItemOutput, CreateCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CreateCustomLineItemRequest](amazon_billing_and_cost_management/models/create_custom_line_item_request.py) \| [CreateCustomLineItemRequestDict](amazon_billing_and_cost_management/models/create_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[CreateCustomLineItemOutput](amazon_billing_and_cost_management/models/create_custom_line_item_output.py), [CreateCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/create_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCustomLineItemOutput](amazon_billing_and_cost_management/models/create_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/create_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_pricing_plan(*, x_amzn_client_token: str | None = None, body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePricingPlanOutput, CreatePricingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePricingPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePricingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CreatePricingPlanRequest](amazon_billing_and_cost_management/models/create_pricing_plan_request.py) \| [CreatePricingPlanRequestDict](amazon_billing_and_cost_management/models/create_pricing_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[CreatePricingPlanOutput](amazon_billing_and_cost_management/models/create_pricing_plan_output.py), [CreatePricingPlanErrorBody](amazon_billing_and_cost_management/errors/create_pricing_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePricingPlanOutput](amazon_billing_and_cost_management/models/create_pricing_plan_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePricingPlanErrorBody](amazon_billing_and_cost_management/errors/create_pricing_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_pricing_rule(*, x_amzn_client_token: str | None = None, body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePricingRuleOutput, CreatePricingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePricingRuleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePricingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CreatePricingRuleRequest](amazon_billing_and_cost_management/models/create_pricing_rule_request.py) \| [CreatePricingRuleRequestDict](amazon_billing_and_cost_management/models/create_pricing_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[CreatePricingRuleOutput](amazon_billing_and_cost_management/models/create_pricing_rule_output.py), [CreatePricingRuleErrorBody](amazon_billing_and_cost_management/errors/create_pricing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePricingRuleOutput](amazon_billing_and_cost_management/models/create_pricing_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePricingRuleErrorBody](amazon_billing_and_cost_management/errors/create_pricing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 402 | <code>[ServiceLimitExceededException](amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_savings_plan(*, body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSavingsPlanResponse, CreateSavingsPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Savings Plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSavingsPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSavingsPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSavingsPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSavingsPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateSavingsPlanRequest](amazon_billing_and_cost_management/models/create_savings_plan_request.py) \| [CreateSavingsPlanRequestDict](amazon_billing_and_cost_management/models/create_savings_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[CreateSavingsPlanResponse](amazon_billing_and_cost_management/models/create_savings_plan_response.py), [CreateSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/create_savings_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSavingsPlanResponse](amazon_billing_and_cost_management/models/create_savings_plan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/create_savings_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 402 | <code>[SavingsplansServiceQuotaExceededException](amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_billing_group(*, body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteBillingGroupOutput, DeleteBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteBillingGroupRequest](amazon_billing_and_cost_management/models/delete_billing_group_request.py) \| [DeleteBillingGroupRequestDict](amazon_billing_and_cost_management/models/delete_billing_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DeleteBillingGroupOutput](amazon_billing_and_cost_management/models/delete_billing_group_output.py), [DeleteBillingGroupErrorBody](amazon_billing_and_cost_management/errors/delete_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteBillingGroupOutput](amazon_billing_and_cost_management/models/delete_billing_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteBillingGroupErrorBody](amazon_billing_and_cost_management/errors/delete_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_line_item(*, body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteCustomLineItemOutput, DeleteCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the custom line item identified by the given ARN in the current, or previous billing period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteCustomLineItemRequest](amazon_billing_and_cost_management/models/delete_custom_line_item_request.py) \| [DeleteCustomLineItemRequestDict](amazon_billing_and_cost_management/models/delete_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DeleteCustomLineItemOutput](amazon_billing_and_cost_management/models/delete_custom_line_item_output.py), [DeleteCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/delete_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteCustomLineItemOutput](amazon_billing_and_cost_management/models/delete_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/delete_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pricing_plan(*, body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePricingPlanOutput, DeletePricingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePricingPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePricingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeletePricingPlanRequest](amazon_billing_and_cost_management/models/delete_pricing_plan_request.py) \| [DeletePricingPlanRequestDict](amazon_billing_and_cost_management/models/delete_pricing_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DeletePricingPlanOutput](amazon_billing_and_cost_management/models/delete_pricing_plan_output.py), [DeletePricingPlanErrorBody](amazon_billing_and_cost_management/errors/delete_pricing_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePricingPlanOutput](amazon_billing_and_cost_management/models/delete_pricing_plan_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePricingPlanErrorBody](amazon_billing_and_cost_management/errors/delete_pricing_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pricing_rule(*, body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePricingRuleOutput, DeletePricingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePricingRuleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePricingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeletePricingRuleRequest](amazon_billing_and_cost_management/models/delete_pricing_rule_request.py) \| [DeletePricingRuleRequestDict](amazon_billing_and_cost_management/models/delete_pricing_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DeletePricingRuleOutput](amazon_billing_and_cost_management/models/delete_pricing_rule_output.py), [DeletePricingRuleErrorBody](amazon_billing_and_cost_management/errors/delete_pricing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePricingRuleOutput](amazon_billing_and_cost_management/models/delete_pricing_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePricingRuleErrorBody](amazon_billing_and_cost_management/errors/delete_pricing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_queued_savings_plan(*, body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteQueuedSavingsPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the queued purchase for the specified Savings Plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_queued_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQueuedSavingsPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_queued_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQueuedSavingsPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteQueuedSavingsPlanRequest](amazon_billing_and_cost_management/models/delete_queued_savings_plan_request.py) \| [DeleteQueuedSavingsPlanRequestDict](amazon_billing_and_cost_management/models/delete_queued_savings_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteQueuedSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/delete_queued_savings_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteQueuedSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/delete_queued_savings_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 402 | <code>[SavingsplansServiceQuotaExceededException](amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_supplemental_tax_registration(*, body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSupplementalTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a supplemental tax registration for a single account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_supplemental_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSupplementalTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_supplemental_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSupplementalTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteSupplementalTaxRegistrationRequest](amazon_billing_and_cost_management/models/delete_supplemental_tax_registration_request.py) \| [DeleteSupplementalTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/delete_supplemental_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSupplementalTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/delete_supplemental_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSupplementalTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/delete_supplemental_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tax_registration(*, body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes tax registration for a single account. This API operation can't be used to delete your tax registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteTaxRegistrationRequest](amazon_billing_and_cost_management/models/delete_tax_registration_request.py) \| [DeleteTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/delete_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/delete_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/delete_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_action_histories(x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetActionHistoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a budget action history detail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_budget_action_histories(
    XAmzTargetDescribeBudgetActionHistories.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION_HISTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionHistoriesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_budget_action_histories(
    XAmzTargetDescribeBudgetActionHistories.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_ACTION_HISTORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetActionHistoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetActionHistoriesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_action_histories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetActionHistoriesErrorBody](amazon_billing_and_cost_management/errors/describe_budget_action_histories_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetActionHistoriesErrorBody](amazon_billing_and_cost_management/errors/describe_budget_action_histories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_notifications_for_account(x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetNotificationsForAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the budget names and notifications that are associated with an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_budget_notifications_for_account(
    XAmzTargetDescribeBudgetNotificationsForAccount.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_NOTIFICATIONS_FOR_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetNotificationsForAccountErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_budget_notifications_for_account(
    XAmzTargetDescribeBudgetNotificationsForAccount.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_NOTIFICATIONS_FOR_ACCOUNT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetNotificationsForAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetNotificationsForAccountOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_notifications_for_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetNotificationsForAccountErrorBody](amazon_billing_and_cost_management/errors/describe_budget_notifications_for_account_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetNotificationsForAccountErrorBody](amazon_billing_and_cost_management/errors/describe_budget_notifications_for_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_budget_performance_history(x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeBudgetPerformanceHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the history for DAILY, MONTHLY, and QUARTERLY budgets. Budget history isn't available for ANNUAL budgets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_budget_performance_history(
    XAmzTargetDescribeBudgetPerformanceHistory.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_PERFORMANCE_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetPerformanceHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_budget_performance_history(
    XAmzTargetDescribeBudgetPerformanceHistory.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_BUDGET_PERFORMANCE_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBudgetPerformanceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeBudgetPerformanceHistoryOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_performance_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeBudgetPerformanceHistoryErrorBody](amazon_billing_and_cost_management/errors/describe_budget_performance_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeBudgetPerformanceHistoryErrorBody](amazon_billing_and_cost_management/errors/describe_budget_performance_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_savings_plan_rates(*, body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSavingsPlanRatesResponse, DescribeSavingsPlanRatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the rates for a specific, existing Savings Plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_savings_plan_rates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlanRatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlanRatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_savings_plan_rates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlanRatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlanRatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSavingsPlanRatesRequest](amazon_billing_and_cost_management/models/describe_savings_plan_rates_request.py) \| [DescribeSavingsPlanRatesRequestDict](amazon_billing_and_cost_management/models/describe_savings_plan_rates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DescribeSavingsPlanRatesResponse](amazon_billing_and_cost_management/models/describe_savings_plan_rates_response.py), [DescribeSavingsPlanRatesErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plan_rates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSavingsPlanRatesResponse](amazon_billing_and_cost_management/models/describe_savings_plan_rates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSavingsPlanRatesErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plan_rates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_savings_plans(*, body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSavingsPlansResponse, DescribeSavingsPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified Savings Plans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_savings_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_savings_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSavingsPlansRequest](amazon_billing_and_cost_management/models/describe_savings_plans_request.py) \| [DescribeSavingsPlansRequestDict](amazon_billing_and_cost_management/models/describe_savings_plans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DescribeSavingsPlansResponse](amazon_billing_and_cost_management/models/describe_savings_plans_response.py), [DescribeSavingsPlansErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSavingsPlansResponse](amazon_billing_and_cost_management/models/describe_savings_plans_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSavingsPlansErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_savings_plans_offering_rates(*, body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSavingsPlansOfferingRatesResponse, DescribeSavingsPlansOfferingRatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the offering rates for Savings Plans you might want to purchase.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_savings_plans_offering_rates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansOfferingRatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansOfferingRatesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_savings_plans_offering_rates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansOfferingRatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansOfferingRatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSavingsPlansOfferingRatesRequest](amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_request.py) \| [DescribeSavingsPlansOfferingRatesRequestDict](amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DescribeSavingsPlansOfferingRatesResponse](amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_response.py), [DescribeSavingsPlansOfferingRatesErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_offering_rates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSavingsPlansOfferingRatesResponse](amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSavingsPlansOfferingRatesErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_offering_rates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_savings_plans_offerings(*, body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeSavingsPlansOfferingsResponse, DescribeSavingsPlansOfferingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the offerings for the specified Savings Plans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_savings_plans_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansOfferingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_savings_plans_offerings()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeSavingsPlansOfferingsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSavingsPlansOfferingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DescribeSavingsPlansOfferingsRequest](amazon_billing_and_cost_management/models/describe_savings_plans_offerings_request.py) \| [DescribeSavingsPlansOfferingsRequestDict](amazon_billing_and_cost_management/models/describe_savings_plans_offerings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DescribeSavingsPlansOfferingsResponse](amazon_billing_and_cost_management/models/describe_savings_plans_offerings_response.py), [DescribeSavingsPlansOfferingsErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_offerings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeSavingsPlansOfferingsResponse](amazon_billing_and_cost_management/models/describe_savings_plans_offerings_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeSavingsPlansOfferingsErrorBody](amazon_billing_and_cost_management/errors/describe_savings_plans_offerings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_services(x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeServicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata for one service or a list of the metadata for all services. Use this without a service code to get the service codes for all services. Use it with a service code, such as AmazonEC2, to get information specific to that service, such as the attribute names available for that service. For example, some of the attribute names available for EC2 are volumeType, maxIopsVolume, operation, locationType, and instanceCapacity10xlarge.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_services(
    XAmzTargetDescribeServices.AWS_PRICE_LIST_SERVICE_DESCRIBE_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServicesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_services(
    XAmzTargetDescribeServices.AWS_PRICE_LIST_SERVICE_DESCRIBE_SERVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeServicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeServicesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_services.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeServicesErrorBody](amazon_billing_and_cost_management/errors/describe_services_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeServicesErrorBody](amazon_billing_and_cost_management/errors/describe_services_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_accounts(*, body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateAccountsOutput, DisassociateAccountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified list of account IDs from the given billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateAccountsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAccountsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_accounts()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateAccountsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisassociateAccountsRequest](amazon_billing_and_cost_management/models/disassociate_accounts_request.py) \| [DisassociateAccountsRequestDict](amazon_billing_and_cost_management/models/disassociate_accounts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DisassociateAccountsOutput](amazon_billing_and_cost_management/models/disassociate_accounts_output.py), [DisassociateAccountsErrorBody](amazon_billing_and_cost_management/errors/disassociate_accounts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateAccountsOutput](amazon_billing_and_cost_management/models/disassociate_accounts_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateAccountsErrorBody](amazon_billing_and_cost_management/errors/disassociate_accounts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_pricing_rules(*, body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociatePricingRulesOutput, DisassociatePricingRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a list of pricing rules from a pricing plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociatePricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociatePricingRulesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociatePricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociatePricingRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DisassociatePricingRulesRequest](amazon_billing_and_cost_management/models/disassociate_pricing_rules_request.py) \| [DisassociatePricingRulesRequestDict](amazon_billing_and_cost_management/models/disassociate_pricing_rules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[DisassociatePricingRulesOutput](amazon_billing_and_cost_management/models/disassociate_pricing_rules_output.py), [DisassociatePricingRulesErrorBody](amazon_billing_and_cost_management/errors/disassociate_pricing_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociatePricingRulesOutput](amazon_billing_and_cost_management/models/disassociate_pricing_rules_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociatePricingRulesErrorBody](amazon_billing_and_cost_management/errors/disassociate_pricing_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_activity(x_amz_target: XAmzTargetGetAccountActivityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountActivityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a specific activity record that is available to the customer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_activity(
    XAmzTargetGetAccountActivity.AWS_FREE_TIER_SERVICE_GET_ACCOUNT_ACTIVITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountActivityErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_activity(
    XAmzTargetGetAccountActivity.AWS_FREE_TIER_SERVICE_GET_ACCOUNT_ACTIVITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountActivityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccountActivityOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_account_activity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAccountActivityErrorBody](amazon_billing_and_cost_management/errors/get_account_activity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountActivityErrorBody](amazon_billing_and_cost_management/errors/get_account_activity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_plan_state(x_amz_target: XAmzTargetGetAccountPlanStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountPlanStateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This returns all of the information related to the state of the account plan related to Free Tier.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_plan_state(
    XAmzTargetGetAccountPlanState.AWS_FREE_TIER_SERVICE_GET_ACCOUNT_PLAN_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPlanStateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_plan_state(
    XAmzTargetGetAccountPlanState.AWS_FREE_TIER_SERVICE_GET_ACCOUNT_PLAN_STATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPlanStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccountPlanStateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_account_plan_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAccountPlanStateErrorBody](amazon_billing_and_cost_management/errors/get_account_plan_state_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountPlanStateErrorBody](amazon_billing_and_cost_management/errors/get_account_plan_state_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_approximate_usage_records(x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetApproximateUsageRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_approximate_usage_records(
    XAmzTargetGetApproximateUsageRecords.AWS_INSIGHTS_INDEX_SERVICE_GET_APPROXIMATE_USAGE_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApproximateUsageRecordsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_approximate_usage_records(
    XAmzTargetGetApproximateUsageRecords.AWS_INSIGHTS_INDEX_SERVICE_GET_APPROXIMATE_USAGE_RECORDS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApproximateUsageRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApproximateUsageRecordsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_approximate_usage_records.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetApproximateUsageRecordsErrorBody](amazon_billing_and_cost_management/errors/get_approximate_usage_records_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetApproximateUsageRecordsErrorBody](amazon_billing_and_cost_management/errors/get_approximate_usage_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_attribute_values(x_amz_target: XAmzTargetGetAttributeValuesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAttributeValuesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For a list of available attributes, see Offer File Definitions in the Billing and Cost Management User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_attribute_values(
    XAmzTargetGetAttributeValues.AWS_PRICE_LIST_SERVICE_GET_ATTRIBUTE_VALUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAttributeValuesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_attribute_values(
    XAmzTargetGetAttributeValues.AWS_PRICE_LIST_SERVICE_GET_ATTRIBUTE_VALUES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAttributeValuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAttributeValuesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_attribute_values.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetAttributeValuesErrorBody](amazon_billing_and_cost_management/errors/get_attribute_values_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAttributeValuesErrorBody](amazon_billing_and_cost_management/errors/get_attribute_values_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_billing_group_cost_report(*, body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBillingGroupCostReportOutput, GetBillingGroupCostReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro forma cost) by Amazon Web Services service for a specific billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_billing_group_cost_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBillingGroupCostReportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingGroupCostReportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_billing_group_cost_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBillingGroupCostReportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingGroupCostReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetBillingGroupCostReportRequest](amazon_billing_and_cost_management/models/get_billing_group_cost_report_request.py) \| [GetBillingGroupCostReportRequestDict](amazon_billing_and_cost_management/models/get_billing_group_cost_report_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetBillingGroupCostReportOutput](amazon_billing_and_cost_management/models/get_billing_group_cost_report_output.py), [GetBillingGroupCostReportErrorBody](amazon_billing_and_cost_management/errors/get_billing_group_cost_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBillingGroupCostReportOutput](amazon_billing_and_cost_management/models/get_billing_group_cost_report_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBillingGroupCostReportErrorBody](amazon_billing_and_cost_management/errors/get_billing_group_cost_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_billing_preferences(x_amz_target: XAmzTargetGetBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBillingPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability: which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical record of sharing changes, and per-credit options.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_billing_preferences(
    XAmzTargetGetBillingPreferences.AWS_BILLING_GET_BILLING_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingPreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_billing_preferences(
    XAmzTargetGetBillingPreferences.AWS_BILLING_GET_BILLING_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBillingPreferencesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_billing_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetBillingPreferencesErrorBody](amazon_billing_and_cost_management/errors/get_billing_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBillingPreferencesErrorBody](amazon_billing_and_cost_management/errors/get_billing_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_billing_transfer_preference(*, body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBillingTransferPreferenceOutput, GetBillingTransferPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the auto billing group creation preference for a billing transfer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_billing_transfer_preference()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBillingTransferPreferenceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingTransferPreferenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_billing_transfer_preference()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBillingTransferPreferenceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBillingTransferPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetBillingTransferPreferenceRequest](amazon_billing_and_cost_management/models/get_billing_transfer_preference_request.py) \| [GetBillingTransferPreferenceRequestDict](amazon_billing_and_cost_management/models/get_billing_transfer_preference_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetBillingTransferPreferenceOutput](amazon_billing_and_cost_management/models/get_billing_transfer_preference_output.py), [GetBillingTransferPreferenceErrorBody](amazon_billing_and_cost_management/errors/get_billing_transfer_preference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBillingTransferPreferenceOutput](amazon_billing_and_cost_management/models/get_billing_transfer_preference_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBillingTransferPreferenceErrorBody](amazon_billing_and_cost_management/errors/get_billing_transfer_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_commitment_purchase_analysis(x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCommitmentPurchaseAnalysisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a commitment purchase analysis result based on the AnalysisId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_commitment_purchase_analysis(
    XAmzTargetGetCommitmentPurchaseAnalysis.AWS_INSIGHTS_INDEX_SERVICE_GET_COMMITMENT_PURCHASE_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCommitmentPurchaseAnalysisErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_commitment_purchase_analysis(
    XAmzTargetGetCommitmentPurchaseAnalysis.AWS_INSIGHTS_INDEX_SERVICE_GET_COMMITMENT_PURCHASE_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCommitmentPurchaseAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCommitmentPurchaseAnalysisOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_commitment_purchase_analysis.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCommitmentPurchaseAnalysisErrorBody](amazon_billing_and_cost_management/errors/get_commitment_purchase_analysis_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCommitmentPurchaseAnalysisErrorBody](amazon_billing_and_cost_management/errors/get_commitment_purchase_analysis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contract_information(x_amz_target: XAmzTargetGetContractInformationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetContractInformationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specific private pricing contract, including its term (duration), eligible payer accounts, investment accounts, and legal entities. This operation is read-only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_contract_information(
    XAmzTargetGetContractInformation.AWS_BILLING_GET_CONTRACT_INFORMATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContractInformationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_contract_information(
    XAmzTargetGetContractInformation.AWS_BILLING_GET_CONTRACT_INFORMATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContractInformationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContractInformationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_contract_information.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetContractInformationErrorBody](amazon_billing_and_cost_management/errors/get_contract_information_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetContractInformationErrorBody](amazon_billing_and_cost_management/errors/get_contract_information_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cost_and_usage_comparisons(x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostAndUsageComparisonsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_cost_and_usage_comparisons(
    XAmzTargetGetCostAndUsageComparisons.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_COMPARISONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageComparisonsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_cost_and_usage_comparisons(
    XAmzTargetGetCostAndUsageComparisons.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_AND_USAGE_COMPARISONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostAndUsageComparisonsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCostAndUsageComparisonsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_and_usage_comparisons.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostAndUsageComparisonsErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_comparisons_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostAndUsageComparisonsErrorBody](amazon_billing_and_cost_management/errors/get_cost_and_usage_comparisons_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cost_comparison_drivers(x_amz_target: XAmzTargetGetCostComparisonDriversOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCostComparisonDriversErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_cost_comparison_drivers(
    XAmzTargetGetCostComparisonDrivers.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_COMPARISON_DRIVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostComparisonDriversErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_cost_comparison_drivers(
    XAmzTargetGetCostComparisonDrivers.AWS_INSIGHTS_INDEX_SERVICE_GET_COST_COMPARISON_DRIVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCostComparisonDriversErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCostComparisonDriversOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_comparison_drivers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCostComparisonDriversErrorBody](amazon_billing_and_cost_management/errors/get_cost_comparison_drivers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCostComparisonDriversErrorBody](amazon_billing_and_cost_management/errors/get_cost_comparison_drivers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credit_allocation_history(x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCreditAllocationHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports pagination and optional filtering to a single credit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_credit_allocation_history(
    XAmzTargetGetCreditAllocationHistory.AWS_BILLING_GET_CREDIT_ALLOCATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditAllocationHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_credit_allocation_history(
    XAmzTargetGetCreditAllocationHistory.AWS_BILLING_GET_CREDIT_ALLOCATION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditAllocationHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCreditAllocationHistoryOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_credit_allocation_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCreditAllocationHistoryErrorBody](amazon_billing_and_cost_management/errors/get_credit_allocation_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCreditAllocationHistoryErrorBody](amazon_billing_and_cost_management/errors/get_credit_allocation_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credits(x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCreditsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled status. When the caller is the management account of a consolidated billing family and payerAccountFlag is true, the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by the account specified in accountId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_credits(XAmzTargetGetCredits.AWS_BILLING_GET_CREDITS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_credits(XAmzTargetGetCredits.AWS_BILLING_GET_CREDITS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCreditsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCreditsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_credits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetCreditsErrorBody](amazon_billing_and_cost_management/errors/get_credits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCreditsErrorBody](amazon_billing_and_cost_management/errors/get_credits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enterprise_support_charge_summary(x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEnterpriseSupportChargeSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_enterprise_support_charge_summary(
    XAmzTargetGetEnterpriseSupportChargeSummary.AWS_BILLING_GET_ENTERPRISE_SUPPORT_CHARGE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnterpriseSupportChargeSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_enterprise_support_charge_summary(
    XAmzTargetGetEnterpriseSupportChargeSummary.AWS_BILLING_GET_ENTERPRISE_SUPPORT_CHARGE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnterpriseSupportChargeSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEnterpriseSupportChargeSummaryOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_enterprise_support_charge_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetEnterpriseSupportChargeSummaryErrorBody](amazon_billing_and_cost_management/errors/get_enterprise_support_charge_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEnterpriseSupportChargeSummaryErrorBody](amazon_billing_and_cost_management/errors/get_enterprise_support_charge_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_enterprise_support_contract_details(x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEnterpriseSupportContractDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Enterprise Support contract details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_enterprise_support_contract_details(
    XAmzTargetGetEnterpriseSupportContractDetails.AWS_BILLING_GET_ENTERPRISE_SUPPORT_CONTRACT_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnterpriseSupportContractDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_enterprise_support_contract_details(
    XAmzTargetGetEnterpriseSupportContractDetails.AWS_BILLING_GET_ENTERPRISE_SUPPORT_CONTRACT_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnterpriseSupportContractDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEnterpriseSupportContractDetailsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_enterprise_support_contract_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetEnterpriseSupportContractDetailsErrorBody](amazon_billing_and_cost_management/errors/get_enterprise_support_contract_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEnterpriseSupportContractDetailsErrorBody](amazon_billing_and_cost_management/errors/get_enterprise_support_contract_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_execution(x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Exports data based on the source data update.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_execution(
    XAmzTargetGetExecution.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExecutionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_execution(
    XAmzTargetGetExecution.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetExecutionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetExecutionErrorBody](amazon_billing_and_cost_management/errors/get_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetExecutionErrorBody](amazon_billing_and_cost_management/errors/get_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_free_tier_usage(x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetFreeTierUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all Free Tier usage objects that match your filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_free_tier_usage(
    XAmzTargetGetFreeTierUsage.AWS_FREE_TIER_SERVICE_GET_FREE_TIER_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFreeTierUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_free_tier_usage(
    XAmzTargetGetFreeTierUsage.AWS_FREE_TIER_SERVICE_GET_FREE_TIER_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFreeTierUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetFreeTierUsageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_free_tier_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetFreeTierUsageErrorBody](amazon_billing_and_cost_management/errors/get_free_tier_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetFreeTierUsageErrorBody](amazon_billing_and_cost_management/errors/get_free_tier_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_invoice_pdf(x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetInvoicePdfErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a URL to download the invoice document and supplemental documents associated with an invoice. The URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the invoicing:GetInvoicePDF policy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_invoice_pdf(XAmzTargetGetInvoicePdf.INVOICING_GET_INVOICE_PDF)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvoicePdfErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_invoice_pdf(
    XAmzTargetGetInvoicePdf.INVOICING_GET_INVOICE_PDF
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInvoicePdfErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInvoicePdfOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_invoice_pdf.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetInvoicePdfErrorBody](amazon_billing_and_cost_management/errors/get_invoice_pdf_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetInvoicePdfErrorBody](amazon_billing_and_cost_management/errors/get_invoice_pdf_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_preferences(x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented—estimated savings after discounts or estimated savings before discounts, for example.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_preferences(
    XAmzTargetGetPreferences.COST_OPTIMIZATION_HUB_SERVICE_GET_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_preferences(
    XAmzTargetGetPreferences.COST_OPTIMIZATION_HUB_SERVICE_GET_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPreferencesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetPreferencesErrorBody](amazon_billing_and_cost_management/errors/get_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPreferencesErrorBody](amazon_billing_and_cost_management/errors/get_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_price_list_file_url(x_amz_target: XAmzTargetGetPriceListFileUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPriceListFileUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This returns the URL that you can retrieve your Price List file from. This URL is based on the PriceListArn and FileFormat that you retrieve from the ListPriceLists response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_price_list_file_url(
    XAmzTargetGetPriceListFileUrl.AWS_PRICE_LIST_SERVICE_GET_PRICE_LIST_FILE_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPriceListFileUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_price_list_file_url(
    XAmzTargetGetPriceListFileUrl.AWS_PRICE_LIST_SERVICE_GET_PRICE_LIST_FILE_URL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPriceListFileUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPriceListFileUrlOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_price_list_file_url.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetPriceListFileUrlErrorBody](amazon_billing_and_cost_management/errors/get_price_list_file_url_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPriceListFileUrlErrorBody](amazon_billing_and_cost_management/errors/get_price_list_file_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_products(x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProductsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all products that match the filter criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_products(XAmzTargetGetProducts.AWS_PRICE_LIST_SERVICE_GET_PRODUCTS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_products(
    XAmzTargetGetProducts.AWS_PRICE_LIST_SERVICE_GET_PRODUCTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProductsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_products.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetProductsErrorBody](amazon_billing_and_cost_management/errors/get_products_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProductsErrorBody](amazon_billing_and_cost_management/errors/get_products_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reservation_coverage(x_amz_target: XAmzTargetGetReservationCoverageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetReservationCoverageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic Compute Cloud, Amazon ElastiCache, Amazon Relational Database Service, or Amazon Redshift usage is covered by a reservation. An organization's management account can see the coverage of the associated member accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter data about reservation usage by the following dimensions: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION INSTANCE_TYPE LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION SERVICE TAG TENANCY To determine valid values for a dimension, use the GetDimensionValues operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_reservation_coverage(
    XAmzTargetGetReservationCoverage.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_COVERAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationCoverageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_reservation_coverage(
    XAmzTargetGetReservationCoverage.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_COVERAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetReservationCoverageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_coverage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetReservationCoverageErrorBody](amazon_billing_and_cost_management/errors/get_reservation_coverage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetReservationCoverageErrorBody](amazon_billing_and_cost_management/errors/get_reservation_coverage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reservation_utilization(x_amz_target: XAmzTargetGetReservationUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetReservationUtilizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the reservation utilization for your account. Management account in an organization have access to member accounts. You can filter data by dimensions in a time period. You can use GetDimensionValues to determine the possible dimension values. Currently, you can group only by SUBSCRIPTION_ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_reservation_utilization(
    XAmzTargetGetReservationUtilization.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationUtilizationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_reservation_utilization(
    XAmzTargetGetReservationUtilization.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationUtilizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetReservationUtilizationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_utilization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetReservationUtilizationErrorBody](amazon_billing_and_cost_management/errors/get_reservation_utilization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetReservationUtilizationErrorBody](amazon_billing_and_cost_management/errors/get_reservation_utilization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource-based policy document attached to the resource in JSON format.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.AWS_BILLING_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_resource_policy(
    XAmzTargetGetResourcePolicy.AWS_BILLING_GET_RESOURCE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourcePolicyOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_resource_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetResourcePolicyErrorBody](amazon_billing_and_cost_management/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_billing_and_cost_management/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_savings_plan_purchase_recommendation_details(x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSavingsPlanPurchaseRecommendationDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that construct the cost, coverage, and utilization charts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_savings_plan_purchase_recommendation_details(
    XAmzTargetGetSavingsPlanPurchaseRecommendationDetails.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLAN_PURCHASE_RECOMMENDATION_DETAILS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlanPurchaseRecommendationDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_savings_plan_purchase_recommendation_details(
    XAmzTargetGetSavingsPlanPurchaseRecommendationDetails.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLAN_PURCHASE_RECOMMENDATION_DETAILS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlanPurchaseRecommendationDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plan_purchase_recommendation_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetSavingsPlanPurchaseRecommendationDetailsErrorBody](amazon_billing_and_cost_management/errors/get_savings_plan_purchase_recommendation_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSavingsPlanPurchaseRecommendationDetailsErrorBody](amazon_billing_and_cost_management/errors/get_savings_plan_purchase_recommendation_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_savings_plans_coverage(x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSavingsPlansCoverageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is covered by a Savings Plan. An organization’s management account can see the coverage of the associated member accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter data for Savings Plans usage with the following dimensions: LINKED_ACCOUNT REGION SERVICE INSTANCE_FAMILY To determine valid values for a dimension, use the GetDimensionValues operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_savings_plans_coverage(
    XAmzTargetGetSavingsPlansCoverage.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_COVERAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansCoverageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_savings_plans_coverage(
    XAmzTargetGetSavingsPlansCoverage.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_COVERAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSavingsPlansCoverageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_coverage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetSavingsPlansCoverageErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_coverage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSavingsPlansCoverageErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_coverage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_savings_plans_utilization(x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSavingsPlansUtilizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly granularity. Management account in an organization have access to member accounts. You can use GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. You can't group by any dimension values for GetSavingsPlansUtilization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_savings_plans_utilization(
    XAmzTargetGetSavingsPlansUtilization.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansUtilizationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_savings_plans_utilization(
    XAmzTargetGetSavingsPlansUtilization.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansUtilizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSavingsPlansUtilizationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_utilization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetSavingsPlansUtilizationErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_utilization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSavingsPlansUtilizationErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_utilization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_savings_plans_utilization_details(x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSavingsPlansUtilizationDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves attribute data along with aggregate utilization and savings data for a given time period. This doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a single response similar to GetSavingsPlanUtilization, but you have the option to make multiple calls to GetSavingsPlanUtilizationDetails by providing individual dates. You can use GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. GetSavingsPlanUtilizationDetails internally groups data by SavingsPlansArn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_savings_plans_utilization_details(
    XAmzTargetGetSavingsPlansUtilizationDetails.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansUtilizationDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_savings_plans_utilization_details(
    XAmzTargetGetSavingsPlansUtilizationDetails.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_UTILIZATION_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansUtilizationDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSavingsPlansUtilizationDetailsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_utilization_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetSavingsPlansUtilizationDetailsErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_utilization_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSavingsPlansUtilizationDetailsErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_utilization_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_table(x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata for the specified table and table properties. This includes the list of columns in the table schema, their data types, and column descriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_table(
    XAmzTargetGetTable.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_table(
    XAmzTargetGetTable.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_GET_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTableOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetTableErrorBody](amazon_billing_and_cost_management/errors/get_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTableErrorBody](amazon_billing_and_cost_management/errors/get_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tax_exemption_types(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTaxExemptionTypesResponse, GetTaxExemptionTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get supported tax exemption types. The IAM action is tax:GetExemptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tax_exemption_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxExemptionTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxExemptionTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tax_exemption_types()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxExemptionTypesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxExemptionTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetTaxExemptionTypesResponse](amazon_billing_and_cost_management/models/get_tax_exemption_types_response.py), [GetTaxExemptionTypesErrorBody](amazon_billing_and_cost_management/errors/get_tax_exemption_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTaxExemptionTypesResponse](amazon_billing_and_cost_management/models/get_tax_exemption_types_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTaxExemptionTypesErrorBody](amazon_billing_and_cost_management/errors/get_tax_exemption_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tax_inheritance(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTaxInheritanceResponse, GetTaxInheritanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The get account tax inheritance status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tax_inheritance()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxInheritanceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxInheritanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tax_inheritance()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxInheritanceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxInheritanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetTaxInheritanceResponse](amazon_billing_and_cost_management/models/get_tax_inheritance_response.py), [GetTaxInheritanceErrorBody](amazon_billing_and_cost_management/errors/get_tax_inheritance_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTaxInheritanceResponse](amazon_billing_and_cost_management/models/get_tax_inheritance_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTaxInheritanceErrorBody](amazon_billing_and_cost_management/errors/get_tax_inheritance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tax_registration(*, body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTaxRegistrationResponse, GetTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves tax registration for a single account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetTaxRegistrationRequest](amazon_billing_and_cost_management/models/get_tax_registration_request.py) \| [GetTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/get_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetTaxRegistrationResponse](amazon_billing_and_cost_management/models/get_tax_registration_response.py), [GetTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/get_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTaxRegistrationResponse](amazon_billing_and_cost_management/models/get_tax_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/get_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tax_registration_document(*, body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTaxRegistrationDocumentResponse, GetTaxRegistrationDocumentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Downloads your tax documents to the Amazon S3 bucket that you specify in your request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tax_registration_document()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxRegistrationDocumentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxRegistrationDocumentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tax_registration_document()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTaxRegistrationDocumentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTaxRegistrationDocumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetTaxRegistrationDocumentRequest](amazon_billing_and_cost_management/models/get_tax_registration_document_request.py) \| [GetTaxRegistrationDocumentRequestDict](amazon_billing_and_cost_management/models/get_tax_registration_document_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[GetTaxRegistrationDocumentResponse](amazon_billing_and_cost_management/models/get_tax_registration_document_response.py), [GetTaxRegistrationDocumentErrorBody](amazon_billing_and_cost_management/errors/get_tax_registration_document_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTaxRegistrationDocumentResponse](amazon_billing_and_cost_management/models/get_tax_registration_document_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTaxRegistrationDocumentErrorBody](amazon_billing_and_cost_management/errors/get_tax_registration_document_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_activities(x_amz_target: XAmzTargetListAccountActivitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccountActivitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of activities that are available. This operation supports pagination and filtering by status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_account_activities(
    XAmzTargetListAccountActivities.AWS_FREE_TIER_SERVICE_LIST_ACCOUNT_ACTIVITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountActivitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_account_activities(
    XAmzTargetListAccountActivities.AWS_FREE_TIER_SERVICE_LIST_ACCOUNT_ACTIVITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountActivitiesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_account_activities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListAccountActivitiesErrorBody](amazon_billing_and_cost_management/errors/list_account_activities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccountActivitiesErrorBody](amazon_billing_and_cost_management/errors/list_account_activities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_associations(*, body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccountAssociationsOutput, ListAccountAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This is a paginated call to list linked accounts that are linked to the payer account for the specified time period. If no information is provided, the current billing period is used. The response will optionally include the billing group that's associated with the linked account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_account_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_account_associations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountAssociationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListAccountAssociationsRequest](amazon_billing_and_cost_management/models/list_account_associations_request.py) \| [ListAccountAssociationsRequestDict](amazon_billing_and_cost_management/models/list_account_associations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListAccountAssociationsOutput](amazon_billing_and_cost_management/models/list_account_associations_output.py), [ListAccountAssociationsErrorBody](amazon_billing_and_cost_management/errors/list_account_associations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccountAssociationsOutput](amazon_billing_and_cost_management/models/list_account_associations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccountAssociationsErrorBody](amazon_billing_and_cost_management/errors/list_account_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_estimate_commitments(x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillEstimateCommitmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the commitments associated with a bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_bill_estimate_commitments(
    XAmzTargetListBillEstimateCommitments.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_COMMITMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateCommitmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_bill_estimate_commitments(
    XAmzTargetListBillEstimateCommitments.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_COMMITMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateCommitmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillEstimateCommitmentsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_commitments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillEstimateCommitmentsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_commitments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillEstimateCommitmentsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_commitments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_estimate_input_commitment_modifications(x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillEstimateInputCommitmentModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the input commitment modifications associated with a bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_bill_estimate_input_commitment_modifications(
    XAmzTargetListBillEstimateInputCommitmentModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_COMMITMENT_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateInputCommitmentModificationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_bill_estimate_input_commitment_modifications(
    XAmzTargetListBillEstimateInputCommitmentModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_COMMITMENT_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateInputCommitmentModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillEstimateInputCommitmentModificationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_input_commitment_modifications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillEstimateInputCommitmentModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_input_commitment_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillEstimateInputCommitmentModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_input_commitment_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_estimate_input_usage_modifications(x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillEstimateInputUsageModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the input usage modifications associated with a bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_bill_estimate_input_usage_modifications(
    XAmzTargetListBillEstimateInputUsageModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_USAGE_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateInputUsageModificationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_bill_estimate_input_usage_modifications(
    XAmzTargetListBillEstimateInputUsageModifications.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_USAGE_MODIFICATIONS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateInputUsageModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillEstimateInputUsageModificationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_input_usage_modifications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillEstimateInputUsageModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_input_usage_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillEstimateInputUsageModificationsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_input_usage_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bill_estimate_line_items(x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillEstimateLineItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the line items associated with a bill estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_bill_estimate_line_items(
    XAmzTargetListBillEstimateLineItems.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_LINE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateLineItemsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_bill_estimate_line_items(
    XAmzTargetListBillEstimateLineItems.AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_LINE_ITEMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillEstimateLineItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillEstimateLineItemsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_line_items.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillEstimateLineItemsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_line_items_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillEstimateLineItemsErrorBody](amazon_billing_and_cost_management/errors/list_bill_estimate_line_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_billing_group_cost_reports(*, body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBillingGroupCostReportsOutput, ListBillingGroupCostReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon Web Services charges based on the associated pricing plan of a billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_billing_group_cost_reports()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupCostReportsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupCostReportsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_billing_group_cost_reports()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupCostReportsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupCostReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListBillingGroupCostReportsRequest](amazon_billing_and_cost_management/models/list_billing_group_cost_reports_request.py) \| [ListBillingGroupCostReportsRequestDict](amazon_billing_and_cost_management/models/list_billing_group_cost_reports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListBillingGroupCostReportsOutput](amazon_billing_and_cost_management/models/list_billing_group_cost_reports_output.py), [ListBillingGroupCostReportsErrorBody](amazon_billing_and_cost_management/errors/list_billing_group_cost_reports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBillingGroupCostReportsOutput](amazon_billing_and_cost_management/models/list_billing_group_cost_reports_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBillingGroupCostReportsErrorBody](amazon_billing_and_cost_management/errors/list_billing_group_cost_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_billing_groups(*, body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBillingGroupsOutput, ListBillingGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a billing group, the current billing period is used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_billing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_billing_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBillingGroupsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListBillingGroupsRequest](amazon_billing_and_cost_management/models/list_billing_groups_request.py) \| [ListBillingGroupsRequestDict](amazon_billing_and_cost_management/models/list_billing_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListBillingGroupsOutput](amazon_billing_and_cost_management/models/list_billing_groups_output.py), [ListBillingGroupsErrorBody](amazon_billing_and_cost_management/errors/list_billing_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBillingGroupsOutput](amazon_billing_and_cost_management/models/list_billing_groups_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBillingGroupsErrorBody](amazon_billing_and_cost_management/errors/list_billing_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_billing_view_segments(x_amz_target: XAmzTargetListBillingViewSegmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBillingViewSegmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the segments of a billing view over a given time period. Each segment identifies the billing domain (PRO_FORMA or BILLABLE) and the account relationships that apply during its time range. If you don't provide an arn, the response includes segments for the caller's PRIMARY billing view. If a mid-period change occurs, the response includes multiple segments, each with its own time range. The response omits hidden segments, so the segments it returns might not cover the entire requested time period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_billing_view_segments(
    XAmzTargetListBillingViewSegments.AWS_BILLING_LIST_BILLING_VIEW_SEGMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingViewSegmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_billing_view_segments(
    XAmzTargetListBillingViewSegments.AWS_BILLING_LIST_BILLING_VIEW_SEGMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBillingViewSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBillingViewSegmentsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_billing_view_segments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBillingViewSegmentsErrorBody](amazon_billing_and_cost_management/errors/list_billing_view_segments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBillingViewSegmentsErrorBody](amazon_billing_and_cost_management/errors/list_billing_view_segments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_business_support_account_charges(x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBusinessSupportAccountChargesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Business Support charges broken down at the linked account level for a given billing month.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_business_support_account_charges(
    XAmzTargetListBusinessSupportAccountCharges.AWS_BILLING_LIST_BUSINESS_SUPPORT_ACCOUNT_CHARGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBusinessSupportAccountChargesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_business_support_account_charges(
    XAmzTargetListBusinessSupportAccountCharges.AWS_BILLING_LIST_BUSINESS_SUPPORT_ACCOUNT_CHARGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBusinessSupportAccountChargesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBusinessSupportAccountChargesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_business_support_account_charges.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBusinessSupportAccountChargesErrorBody](amazon_billing_and_cost_management/errors/list_business_support_account_charges_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBusinessSupportAccountChargesErrorBody](amazon_billing_and_cost_management/errors/list_business_support_account_charges_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_business_support_subscription_history(x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListBusinessSupportSubscriptionHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the history of Business Support subscription contracts across accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_business_support_subscription_history(
    XAmzTargetListBusinessSupportSubscriptionHistory.AWS_BILLING_LIST_BUSINESS_SUPPORT_SUBSCRIPTION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBusinessSupportSubscriptionHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_business_support_subscription_history(
    XAmzTargetListBusinessSupportSubscriptionHistory.AWS_BILLING_LIST_BUSINESS_SUPPORT_SUBSCRIPTION_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBusinessSupportSubscriptionHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBusinessSupportSubscriptionHistoryOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_business_support_subscription_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListBusinessSupportSubscriptionHistoryErrorBody](amazon_billing_and_cost_management/errors/list_business_support_subscription_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListBusinessSupportSubscriptionHistoryErrorBody](amazon_billing_and_cost_management/errors/list_business_support_subscription_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_commitment_purchase_analyses(x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCommitmentPurchaseAnalysesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the commitment purchase analyses for your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_commitment_purchase_analyses(
    XAmzTargetListCommitmentPurchaseAnalyses.AWS_INSIGHTS_INDEX_SERVICE_LIST_COMMITMENT_PURCHASE_ANALYSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCommitmentPurchaseAnalysesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_commitment_purchase_analyses(
    XAmzTargetListCommitmentPurchaseAnalyses.AWS_INSIGHTS_INDEX_SERVICE_LIST_COMMITMENT_PURCHASE_ANALYSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCommitmentPurchaseAnalysesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCommitmentPurchaseAnalysesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_commitment_purchase_analyses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCommitmentPurchaseAnalysesErrorBody](amazon_billing_and_cost_management/errors/list_commitment_purchase_analyses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCommitmentPurchaseAnalysesErrorBody](amazon_billing_and_cost_management/errors/list_commitment_purchase_analyses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contractual_investment_summaries(x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContractualInvestmentSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the investment summaries within a specific private pricing contract. This operation is read-only and paginated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_contractual_investment_summaries(
    XAmzTargetListContractualInvestmentSummaries.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_contractual_investment_summaries(
    XAmzTargetListContractualInvestmentSummaries.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContractualInvestmentSummariesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investment_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListContractualInvestmentSummariesErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investment_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContractualInvestmentSummariesErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investment_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contractual_investments(x_amz_target: XAmzTargetListContractualInvestmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListContractualInvestmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the investments within a specific investment summary. This operation is read-only and paginated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_contractual_investments(
    XAmzTargetListContractualInvestments.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_contractual_investments(
    XAmzTargetListContractualInvestments.AWS_BILLING_LIST_CONTRACTUAL_INVESTMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListContractualInvestmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContractualInvestmentsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListContractualInvestmentsErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investments_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListContractualInvestmentsErrorBody](amazon_billing_and_cost_management/errors/list_contractual_investments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cost_allocation_tag_backfill_history(x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCostAllocationTagBackfillHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of your historical cost allocation tag backfill requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_cost_allocation_tag_backfill_history(
    XAmzTargetListCostAllocationTagBackfillHistory.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAG_BACKFILL_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostAllocationTagBackfillHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_cost_allocation_tag_backfill_history(
    XAmzTargetListCostAllocationTagBackfillHistory.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAG_BACKFILL_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostAllocationTagBackfillHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCostAllocationTagBackfillHistoryOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_allocation_tag_backfill_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCostAllocationTagBackfillHistoryErrorBody](amazon_billing_and_cost_management/errors/list_cost_allocation_tag_backfill_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCostAllocationTagBackfillHistoryErrorBody](amazon_billing_and_cost_management/errors/list_cost_allocation_tag_backfill_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cost_category_resource_associations(x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCostCategoryResourceAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns resource associations of all cost categories defined in the account. You have the option to use CostCategoryArn to get the association for a specific cost category. ListCostCategoryResourceAssociations supports pagination. The request can have a MaxResults range up to 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_cost_category_resource_associations(
    XAmzTargetListCostCategoryResourceAssociations.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_RESOURCE_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryResourceAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_cost_category_resource_associations(
    XAmzTargetListCostCategoryResourceAssociations.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_RESOURCE_ASSOCIATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostCategoryResourceAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCostCategoryResourceAssociationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_resource_associations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCostCategoryResourceAssociationsErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_resource_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCostCategoryResourceAssociationsErrorBody](amazon_billing_and_cost_management/errors/list_cost_category_resource_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_line_item_versions(*, body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomLineItemVersionsOutput, ListCustomLineItemVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paginated call to get a list of all custom line item versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_custom_line_item_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomLineItemVersionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomLineItemVersionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_custom_line_item_versions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomLineItemVersionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomLineItemVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListCustomLineItemVersionsRequest](amazon_billing_and_cost_management/models/list_custom_line_item_versions_request.py) \| [ListCustomLineItemVersionsRequestDict](amazon_billing_and_cost_management/models/list_custom_line_item_versions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListCustomLineItemVersionsOutput](amazon_billing_and_cost_management/models/list_custom_line_item_versions_output.py), [ListCustomLineItemVersionsErrorBody](amazon_billing_and_cost_management/errors/list_custom_line_item_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomLineItemVersionsOutput](amazon_billing_and_cost_management/models/list_custom_line_item_versions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomLineItemVersionsErrorBody](amazon_billing_and_cost_management/errors/list_custom_line_item_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_line_items(*, body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCustomLineItemsOutput, ListCustomLineItemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't provide a billing period, the current billing period is used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_custom_line_items()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomLineItemsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomLineItemsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_custom_line_items()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCustomLineItemsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCustomLineItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListCustomLineItemsRequest](amazon_billing_and_cost_management/models/list_custom_line_items_request.py) \| [ListCustomLineItemsRequestDict](amazon_billing_and_cost_management/models/list_custom_line_items_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListCustomLineItemsOutput](amazon_billing_and_cost_management/models/list_custom_line_items_output.py), [ListCustomLineItemsErrorBody](amazon_billing_and_cost_management/errors/list_custom_line_items_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCustomLineItemsOutput](amazon_billing_and_cost_management/models/list_custom_line_items_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCustomLineItemsErrorBody](amazon_billing_and_cost_management/errors/list_custom_line_items_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_efficiency_metrics(x_amz_target: XAmzTargetListEfficiencyMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEfficiencyMetricsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and measures how effectively you're optimizing your Cloud resources. The operation supports both daily and monthly time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned as time-series data, enabling you to analyze trends in your cost optimization performance over the specified time period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_efficiency_metrics(
    XAmzTargetListEfficiencyMetrics.COST_OPTIMIZATION_HUB_SERVICE_LIST_EFFICIENCY_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEfficiencyMetricsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_efficiency_metrics(
    XAmzTargetListEfficiencyMetrics.COST_OPTIMIZATION_HUB_SERVICE_LIST_EFFICIENCY_METRICS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEfficiencyMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEfficiencyMetricsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_efficiency_metrics.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListEfficiencyMetricsErrorBody](amazon_billing_and_cost_management/errors/list_efficiency_metrics_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEfficiencyMetricsErrorBody](amazon_billing_and_cost_management/errors/list_efficiency_metrics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_enrollment_statuses(x_amz_target: XAmzTargetListEnrollmentStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEnrollmentStatusesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled under the organization.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_enrollment_statuses(
    XAmzTargetListEnrollmentStatuses.COST_OPTIMIZATION_HUB_SERVICE_LIST_ENROLLMENT_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnrollmentStatusesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_enrollment_statuses(
    XAmzTargetListEnrollmentStatuses.COST_OPTIMIZATION_HUB_SERVICE_LIST_ENROLLMENT_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnrollmentStatusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEnrollmentStatusesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_enrollment_statuses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListEnrollmentStatusesErrorBody](amazon_billing_and_cost_management/errors/list_enrollment_statuses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEnrollmentStatusesErrorBody](amazon_billing_and_cost_management/errors/list_enrollment_statuses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_enterprise_support_linked_account_charges(x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEnterpriseSupportLinkedAccountChargesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns Support-eligible spend broken down at linked account level.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_enterprise_support_linked_account_charges(
    XAmzTargetListEnterpriseSupportLinkedAccountCharges.AWS_BILLING_LIST_ENTERPRISE_SUPPORT_LINKED_ACCOUNT_CHARGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnterpriseSupportLinkedAccountChargesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_enterprise_support_linked_account_charges(
    XAmzTargetListEnterpriseSupportLinkedAccountCharges.AWS_BILLING_LIST_ENTERPRISE_SUPPORT_LINKED_ACCOUNT_CHARGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnterpriseSupportLinkedAccountChargesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_enterprise_support_linked_account_charges.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListEnterpriseSupportLinkedAccountChargesErrorBody](amazon_billing_and_cost_management/errors/list_enterprise_support_linked_account_charges_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEnterpriseSupportLinkedAccountChargesErrorBody](amazon_billing_and_cost_management/errors/list_enterprise_support_linked_account_charges_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_executions(x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the historical executions for the export.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_executions(
    XAmzTargetListExecutions.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExecutionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_executions(
    XAmzTargetListExecutions.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_EXECUTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExecutionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListExecutionsErrorBody](amazon_billing_and_cost_management/errors/list_executions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExecutionsErrorBody](amazon_billing_and_cost_management/errors/list_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_invoice_summaries(x_amz_target: XAmzTargetListInvoiceSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListInvoiceSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves your invoice details programmatically, without line item details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_invoice_summaries(
    XAmzTargetListInvoiceSummaries.INVOICING_LIST_INVOICE_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvoiceSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_invoice_summaries(
    XAmzTargetListInvoiceSummaries.INVOICING_LIST_INVOICE_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInvoiceSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInvoiceSummariesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_invoice_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListInvoiceSummariesErrorBody](amazon_billing_and_cost_management/errors/list_invoice_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListInvoiceSummariesErrorBody](amazon_billing_and_cost_management/errors/list_invoice_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_price_lists(x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPriceListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This returns a list of Price List references that the requester if authorized to view, given a ServiceCode, CurrencyCode, and an EffectiveDate. Use without a RegionCode filter to list Price List references from all available Amazon Web Services Regions. Use with a RegionCode filter to get the Price List reference that's specific to a specific Amazon Web Services Region. You can use the PriceListArn from the response to get your preferred Price List files through the GetPriceListFileUrl API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_price_lists(
    XAmzTargetListPriceLists.AWS_PRICE_LIST_SERVICE_LIST_PRICE_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPriceListsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_price_lists(
    XAmzTargetListPriceLists.AWS_PRICE_LIST_SERVICE_LIST_PRICE_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPriceListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPriceListsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_price_lists.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListPriceListsErrorBody](amazon_billing_and_cost_management/errors/list_price_lists_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPriceListsErrorBody](amazon_billing_and_cost_management/errors/list_price_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pricing_plans(*, body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPricingPlansOutput, ListPricingPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A paginated call to get pricing plans for the given billing period. If you don't provide a billing period, the current billing period is used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_pricing_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingPlansOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingPlansErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_pricing_plans()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingPlansOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPricingPlansRequest](amazon_billing_and_cost_management/models/list_pricing_plans_request.py) \| [ListPricingPlansRequestDict](amazon_billing_and_cost_management/models/list_pricing_plans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListPricingPlansOutput](amazon_billing_and_cost_management/models/list_pricing_plans_output.py), [ListPricingPlansErrorBody](amazon_billing_and_cost_management/errors/list_pricing_plans_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPricingPlansOutput](amazon_billing_and_cost_management/models/list_pricing_plans_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPricingPlansErrorBody](amazon_billing_and_cost_management/errors/list_pricing_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pricing_plans_associated_with_pricing_rule(*, body: ListPricingPlansAssociatedWithPricingRuleRequest | ListPricingPlansAssociatedWithPricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPricingPlansAssociatedWithPricingRuleOutput, ListPricingPlansAssociatedWithPricingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of the pricing plans that are associated with a pricing rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_pricing_plans_associated_with_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingPlansAssociatedWithPricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingPlansAssociatedWithPricingRuleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_pricing_plans_associated_with_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingPlansAssociatedWithPricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingPlansAssociatedWithPricingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPricingPlansAssociatedWithPricingRuleRequest](amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_request.py) \| [ListPricingPlansAssociatedWithPricingRuleRequestDict](amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListPricingPlansAssociatedWithPricingRuleOutput](amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_output.py), [ListPricingPlansAssociatedWithPricingRuleErrorBody](amazon_billing_and_cost_management/errors/list_pricing_plans_associated_with_pricing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPricingPlansAssociatedWithPricingRuleOutput](amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPricingPlansAssociatedWithPricingRuleErrorBody](amazon_billing_and_cost_management/errors/list_pricing_plans_associated_with_pricing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pricing_rules(*, body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPricingRulesOutput, ListPricingRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingRulesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_pricing_rules()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPricingRulesRequest](amazon_billing_and_cost_management/models/list_pricing_rules_request.py) \| [ListPricingRulesRequestDict](amazon_billing_and_cost_management/models/list_pricing_rules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListPricingRulesOutput](amazon_billing_and_cost_management/models/list_pricing_rules_output.py), [ListPricingRulesErrorBody](amazon_billing_and_cost_management/errors/list_pricing_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPricingRulesOutput](amazon_billing_and_cost_management/models/list_pricing_rules_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPricingRulesErrorBody](amazon_billing_and_cost_management/errors/list_pricing_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pricing_rules_associated_to_pricing_plan(*, body: ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPricingRulesAssociatedToPricingPlanOutput, ListPricingRulesAssociatedToPricingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the pricing rules that are associated with a pricing plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_pricing_rules_associated_to_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingRulesAssociatedToPricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingRulesAssociatedToPricingPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_pricing_rules_associated_to_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPricingRulesAssociatedToPricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPricingRulesAssociatedToPricingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListPricingRulesAssociatedToPricingPlanRequest](amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_request.py) \| [ListPricingRulesAssociatedToPricingPlanRequestDict](amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListPricingRulesAssociatedToPricingPlanOutput](amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_output.py), [ListPricingRulesAssociatedToPricingPlanErrorBody](amazon_billing_and_cost_management/errors/list_pricing_rules_associated_to_pricing_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPricingRulesAssociatedToPricingPlanOutput](amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPricingRulesAssociatedToPricingPlanErrorBody](amazon_billing_and_cost_management/errors/list_pricing_rules_associated_to_pricing_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_procurement_portal_suppliers(x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProcurementPortalSuppliersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the suppliers configured for a specified procurement portal, including supplier identifiers and associated metadata. For faster, more reliable responses, use pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_procurement_portal_suppliers(
    XAmzTargetListProcurementPortalSuppliers.INVOICING_LIST_PROCUREMENT_PORTAL_SUPPLIERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalSuppliersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_procurement_portal_suppliers(
    XAmzTargetListProcurementPortalSuppliers.INVOICING_LIST_PROCUREMENT_PORTAL_SUPPLIERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalSuppliersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProcurementPortalSuppliersOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portal_suppliers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListProcurementPortalSuppliersErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portal_suppliers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProcurementPortalSuppliersErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portal_suppliers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_procurement_portals(x_amz_target: XAmzTargetListProcurementPortalsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProcurementPortalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the supported document and attachment types. For faster, more reliable responses, use pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_procurement_portals(
    XAmzTargetListProcurementPortals.INVOICING_LIST_PROCUREMENT_PORTALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_procurement_portals(
    XAmzTargetListProcurementPortals.INVOICING_LIST_PROCUREMENT_PORTALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProcurementPortalsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portals.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListProcurementPortalsErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portals_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProcurementPortalsErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recommendation_summaries(x_amz_target: XAmzTargetListRecommendationSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRecommendationSummariesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a concise representation of savings estimates for resources. Also returns de-duped savings across different types of recommendations. The following filters are not supported for this API: recommendationIds, resourceArns, and resourceIds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_recommendation_summaries(
    XAmzTargetListRecommendationSummaries.COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendationSummariesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_recommendation_summaries(
    XAmzTargetListRecommendationSummaries.COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATION_SUMMARIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendationSummariesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRecommendationSummariesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommendation_summaries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListRecommendationSummariesErrorBody](amazon_billing_and_cost_management/errors/list_recommendation_summaries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRecommendationSummariesErrorBody](amazon_billing_and_cost_management/errors/list_recommendation_summaries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recommended_actions(x_amz_target: XAmzTargetListRecommendedActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRecommendedActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of recommended actions that match the filter criteria.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_recommended_actions(
    XAmzTargetListRecommendedActions.AWS_BILLING_AND_COST_MANAGEMENT_RECOMMENDED_ACTIONS_LIST_RECOMMENDED_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_recommended_actions(
    XAmzTargetListRecommendedActions.AWS_BILLING_AND_COST_MANAGEMENT_RECOMMENDED_ACTIONS_LIST_RECOMMENDED_ACTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendedActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRecommendedActionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommended_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListRecommendedActionsErrorBody](amazon_billing_and_cost_management/errors/list_recommended_actions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRecommendedActionsErrorBody](amazon_billing_and_cost_management/errors/list_recommended_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resources_associated_to_custom_line_item(*, body: ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListResourcesAssociatedToCustomLineItemOutput, ListResourcesAssociatedToCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the resources that are associated to a custom line item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_resources_associated_to_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourcesAssociatedToCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourcesAssociatedToCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_resources_associated_to_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourcesAssociatedToCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourcesAssociatedToCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListResourcesAssociatedToCustomLineItemRequest](amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_request.py) \| [ListResourcesAssociatedToCustomLineItemRequestDict](amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListResourcesAssociatedToCustomLineItemOutput](amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_output.py), [ListResourcesAssociatedToCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/list_resources_associated_to_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListResourcesAssociatedToCustomLineItemOutput](amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListResourcesAssociatedToCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/list_resources_associated_to_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_savings_plans_purchase_recommendation_generation(x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSavingsPlansPurchaseRecommendationGenerationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of your historical recommendation generations within the past 30 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_savings_plans_purchase_recommendation_generation(
    XAmzTargetListSavingsPlansPurchaseRecommendationGeneration.AWS_INSIGHTS_INDEX_SERVICE_LIST_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSavingsPlansPurchaseRecommendationGenerationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_savings_plans_purchase_recommendation_generation(
    XAmzTargetListSavingsPlansPurchaseRecommendationGeneration.AWS_INSIGHTS_INDEX_SERVICE_LIST_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSavingsPlansPurchaseRecommendationGenerationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_savings_plans_purchase_recommendation_generation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListSavingsPlansPurchaseRecommendationGenerationErrorBody](amazon_billing_and_cost_management/errors/list_savings_plans_purchase_recommendation_generation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSavingsPlansPurchaseRecommendationGenerationErrorBody](amazon_billing_and_cost_management/errors/list_savings_plans_purchase_recommendation_generation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_supplemental_tax_registrations(*, body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSupplementalTaxRegistrationsResponse, ListSupplementalTaxRegistrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves supplemental tax registrations for a single account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_supplemental_tax_registrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSupplementalTaxRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSupplementalTaxRegistrationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_supplemental_tax_registrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSupplementalTaxRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSupplementalTaxRegistrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListSupplementalTaxRegistrationsRequest](amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_request.py) \| [ListSupplementalTaxRegistrationsRequestDict](amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListSupplementalTaxRegistrationsResponse](amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_response.py), [ListSupplementalTaxRegistrationsErrorBody](amazon_billing_and_cost_management/errors/list_supplemental_tax_registrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSupplementalTaxRegistrationsResponse](amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSupplementalTaxRegistrationsErrorBody](amazon_billing_and_cost_management/errors/list_supplemental_tax_registrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all available tables in data exports.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tables(
    XAmzTargetListTables.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tables(
    XAmzTargetListTables.AWS_BILLING_AND_COST_MANAGEMENT_DATA_EXPORTS_LIST_TABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTablesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListTablesErrorBody](amazon_billing_and_cost_management/errors/list_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTablesErrorBody](amazon_billing_and_cost_management/errors/list_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tax_exemptions(*, body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTaxExemptionsResponse, ListTaxExemptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is tax:GetExemptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tax_exemptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTaxExemptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaxExemptionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tax_exemptions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTaxExemptionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaxExemptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTaxExemptionsRequest](amazon_billing_and_cost_management/models/list_tax_exemptions_request.py) \| [ListTaxExemptionsRequestDict](amazon_billing_and_cost_management/models/list_tax_exemptions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListTaxExemptionsResponse](amazon_billing_and_cost_management/models/list_tax_exemptions_response.py), [ListTaxExemptionsErrorBody](amazon_billing_and_cost_management/errors/list_tax_exemptions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTaxExemptionsResponse](amazon_billing_and_cost_management/models/list_tax_exemptions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTaxExemptionsErrorBody](amazon_billing_and_cost_management/errors/list_tax_exemptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tax_registrations(*, body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTaxRegistrationsResponse, ListTaxRegistrationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to retrieve up to 100 accounts' tax registrations in one call (default 50).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tax_registrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTaxRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaxRegistrationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tax_registrations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTaxRegistrationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTaxRegistrationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTaxRegistrationsRequest](amazon_billing_and_cost_management/models/list_tax_registrations_request.py) \| [ListTaxRegistrationsRequestDict](amazon_billing_and_cost_management/models/list_tax_registrations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ListTaxRegistrationsResponse](amazon_billing_and_cost_management/models/list_tax_registrations_response.py), [ListTaxRegistrationsErrorBody](amazon_billing_and_cost_management/errors/list_tax_registrations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTaxRegistrationsResponse](amazon_billing_and_cost_management/models/list_tax_registrations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTaxRegistrationsErrorBody](amazon_billing_and_cost_management/errors/list_tax_registrations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def provide_anomaly_feedback(x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ProvideAnomalyFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the feedback property of a given cost anomaly.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.provide_anomaly_feedback(
    XAmzTargetAwsCostExplorerServiceOperationsApi.AWS_INSIGHTS_INDEX_SERVICE_PROVIDE_ANOMALY_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProvideAnomalyFeedbackErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.provide_anomaly_feedback(
    XAmzTargetAwsCostExplorerServiceOperationsApi.AWS_INSIGHTS_INDEX_SERVICE_PROVIDE_ANOMALY_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ProvideAnomalyFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceOperationsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ProvideAnomalyFeedbackErrorBody](amazon_billing_and_cost_management/errors/provide_anomaly_feedback_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ProvideAnomalyFeedbackErrorBody](amazon_billing_and_cost_management/errors/provide_anomaly_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_supplemental_tax_registration(*, body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutSupplementalTaxRegistrationResponse, PutSupplementalTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stores supplemental tax registration for a single account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_supplemental_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutSupplementalTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSupplementalTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_supplemental_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutSupplementalTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSupplementalTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutSupplementalTaxRegistrationRequest](amazon_billing_and_cost_management/models/put_supplemental_tax_registration_request.py) \| [PutSupplementalTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/put_supplemental_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[PutSupplementalTaxRegistrationResponse](amazon_billing_and_cost_management/models/put_supplemental_tax_registration_response.py), [PutSupplementalTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/put_supplemental_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutSupplementalTaxRegistrationResponse](amazon_billing_and_cost_management/models/put_supplemental_tax_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutSupplementalTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/put_supplemental_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_tax_exemption(*, body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutTaxExemptionResponse, PutTaxExemptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM action is tax:UpdateExemptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_tax_exemption()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutTaxExemptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxExemptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_tax_exemption()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutTaxExemptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxExemptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutTaxExemptionRequest](amazon_billing_and_cost_management/models/put_tax_exemption_request.py) \| [PutTaxExemptionRequestDict](amazon_billing_and_cost_management/models/put_tax_exemption_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[PutTaxExemptionResponse](amazon_billing_and_cost_management/models/put_tax_exemption_response.py), [PutTaxExemptionErrorBody](amazon_billing_and_cost_management/errors/put_tax_exemption_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutTaxExemptionResponse](amazon_billing_and_cost_management/models/put_tax_exemption_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutTaxExemptionErrorBody](amazon_billing_and_cost_management/errors/put_tax_exemption_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AttachmentUploadException](amazon_billing_and_cost_management/models/attachment_upload_exception.py)</code> |
| 401 | <code>[AccessDeniedException](amazon_billing_and_cost_management/models/access_denied_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 413 | <code>[CaseCreationLimitExceededException](amazon_billing_and_cost_management/models/case_creation_limit_exceeded_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_tax_inheritance(*, body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutTaxInheritanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The updated tax inheritance status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_tax_inheritance()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxInheritanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_tax_inheritance()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxInheritanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GetTaxInheritanceResponse](amazon_billing_and_cost_management/models/get_tax_inheritance_response.py) \| [GetTaxInheritanceResponseDict](amazon_billing_and_cost_management/models/get_tax_inheritance_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [PutTaxInheritanceErrorBody](amazon_billing_and_cost_management/errors/put_tax_inheritance_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutTaxInheritanceErrorBody](amazon_billing_and_cost_management/errors/put_tax_inheritance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 404 | <code>[TaxResourceNotFoundException](amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_tax_registration(*, body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutTaxRegistrationResponse, PutTaxRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll need to delete the pending TRN first. To call this API operation for specific countries, see the following country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the tax registration process in the Payment preferences page in the Billing and Cost Management console. After your TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created through Organizations, you can call this API operation when you don't have a billing address. Colombia You can provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT document, you do not need to provide address and legal name. These will be populated based on your document. Georgia The valid personType values are Physical Person and Business. Indonesia PutTaxRegistration: The

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_tax_registration()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutTaxRegistrationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutTaxRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutTaxRegistrationRequest](amazon_billing_and_cost_management/models/put_tax_registration_request.py) \| [PutTaxRegistrationRequestDict](amazon_billing_and_cost_management/models/put_tax_registration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[PutTaxRegistrationResponse](amazon_billing_and_cost_management/models/put_tax_registration_response.py), [PutTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/put_tax_registration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutTaxRegistrationResponse](amazon_billing_and_cost_management/models/put_tax_registration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutTaxRegistrationErrorBody](amazon_billing_and_cost_management/errors/put_tax_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[TaxValidationException](amazon_billing_and_cost_management/models/tax_validation_exception.py)</code> |
| 409 | <code>[TaxConflictException](amazon_billing_and_cost_management/models/tax_conflict_exception.py)</code> |
| 500 | <code>[TaxInternalServerException](amazon_billing_and_cost_management/models/tax_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def redeem_credits(x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RedeemCreditsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new credit is added to the account's credit ledger with the amount, validity period, and applicable products defined by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit application order.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.redeem_credits(XAmzTargetRedeemCredits.AWS_BILLING_REDEEM_CREDITS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedeemCreditsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.redeem_credits(
    XAmzTargetRedeemCredits.AWS_BILLING_REDEEM_CREDITS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedeemCreditsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRedeemCreditsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_redeem_credits.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [RedeemCreditsErrorBody](amazon_billing_and_cost_management/errors/redeem_credits_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RedeemCreditsErrorBody](amazon_billing_and_cost_management/errors/redeem_credits_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def return_savings_plan(*, body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReturnSavingsPlanResponse, ReturnSavingsPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the specified Savings Plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.return_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReturnSavingsPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReturnSavingsPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.return_savings_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReturnSavingsPlanResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ReturnSavingsPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ReturnSavingsPlanRequest](amazon_billing_and_cost_management/models/return_savings_plan_request.py) \| [ReturnSavingsPlanRequestDict](amazon_billing_and_cost_management/models/return_savings_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[ReturnSavingsPlanResponse](amazon_billing_and_cost_management/models/return_savings_plan_response.py), [ReturnSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/return_savings_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReturnSavingsPlanResponse](amazon_billing_and_cost_management/models/return_savings_plan_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ReturnSavingsPlanErrorBody](amazon_billing_and_cost_management/errors/return_savings_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 402 | <code>[SavingsplansServiceQuotaExceededException](amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_procurement_portal_validation(x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SendProcurementPortalValidationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Sends a validation request for a procurement portal preference. This operation initiates the validation process by issuing a validation code that confirms ownership and connectivity of the configured procurement portal endpoint. Use VerifyProcurementPortalValidation to submit the received code and complete validation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.send_procurement_portal_validation(
    XAmzTargetSendProcurementPortalValidation.INVOICING_SEND_PROCUREMENT_PORTAL_VALIDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendProcurementPortalValidationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.send_procurement_portal_validation(
    XAmzTargetSendProcurementPortalValidation.INVOICING_SEND_PROCUREMENT_PORTAL_VALIDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendProcurementPortalValidationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSendProcurementPortalValidationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_send_procurement_portal_validation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [SendProcurementPortalValidationErrorBody](amazon_billing_and_cost_management/errors/send_procurement_portal_validation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SendProcurementPortalValidationErrorBody](amazon_billing_and_cost_management/errors/send_procurement_portal_validation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_commitment_purchase_analysis(x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartCommitmentPurchaseAnalysisErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_commitment_purchase_analysis(
    XAmzTargetStartCommitmentPurchaseAnalysis.AWS_INSIGHTS_INDEX_SERVICE_START_COMMITMENT_PURCHASE_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCommitmentPurchaseAnalysisErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_commitment_purchase_analysis(
    XAmzTargetStartCommitmentPurchaseAnalysis.AWS_INSIGHTS_INDEX_SERVICE_START_COMMITMENT_PURCHASE_ANALYSIS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCommitmentPurchaseAnalysisErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartCommitmentPurchaseAnalysisOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_start_commitment_purchase_analysis.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [StartCommitmentPurchaseAnalysisErrorBody](amazon_billing_and_cost_management/errors/start_commitment_purchase_analysis_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartCommitmentPurchaseAnalysisErrorBody](amazon_billing_and_cost_management/errors/start_commitment_purchase_analysis_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_cost_allocation_tag_backfill(x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartCostAllocationTagBackfillErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Request a cost allocation tag backfill. This will backfill the activation status (either active or inactive) for all tag keys from para:BackfillFrom up to the time this request is made. You can request a backfill once every 24 hours.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_cost_allocation_tag_backfill(
    XAmzTargetStartCostAllocationTagBackfill.AWS_INSIGHTS_INDEX_SERVICE_START_COST_ALLOCATION_TAG_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCostAllocationTagBackfillErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_cost_allocation_tag_backfill(
    XAmzTargetStartCostAllocationTagBackfill.AWS_INSIGHTS_INDEX_SERVICE_START_COST_ALLOCATION_TAG_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartCostAllocationTagBackfillErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartCostAllocationTagBackfillOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_start_cost_allocation_tag_backfill.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [StartCostAllocationTagBackfillErrorBody](amazon_billing_and_cost_management/errors/start_cost_allocation_tag_backfill_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartCostAllocationTagBackfillErrorBody](amazon_billing_and_cost_management/errors/start_cost_allocation_tag_backfill_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_savings_plans_purchase_recommendation_generation(x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartSavingsPlansPurchaseRecommendationGenerationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You can refresh Savings Plans recommendations up to three times daily for a consolidated billing family. StartSavingsPlansPurchaseRecommendationGeneration has no request syntax because no input parameters are needed to support this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_savings_plans_purchase_recommendation_generation(
    XAmzTargetStartSavingsPlansPurchaseRecommendationGeneration.AWS_INSIGHTS_INDEX_SERVICE_START_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSavingsPlansPurchaseRecommendationGenerationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_savings_plans_purchase_recommendation_generation(
    XAmzTargetStartSavingsPlansPurchaseRecommendationGeneration.AWS_INSIGHTS_INDEX_SERVICE_START_SAVINGS_PLANS_PURCHASE_RECOMMENDATION_GENERATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartSavingsPlansPurchaseRecommendationGenerationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_start_savings_plans_purchase_recommendation_generation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [StartSavingsPlansPurchaseRecommendationGenerationErrorBody](amazon_billing_and_cost_management/errors/start_savings_plans_purchase_recommendation_generation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartSavingsPlansPurchaseRecommendationGenerationErrorBody](amazon_billing_and_cost_management/errors/start_savings_plans_purchase_recommendation_generation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource are not specified in the request parameters, they are not changed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to which to add tags. |
| <code>body</code> | <code>[TagsRequest](amazon_billing_and_cost_management/models/tags_request.py) \| [TagsRequestDict](amazon_billing_and_cost_management/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_billing_and_cost_management/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_billing_and_cost_management/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_aws_cost_explorer_service_operations_api(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceAwsCostExplorerServiceOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

An API operation for adding one or more tags (key-value pairs) to a resource. You can use the TagResource operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value you specify replaces the previous value for that tag. Although the maximum number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource_aws_cost_explorer_service_operations_api(
    XAmzTargetTagResource.AWS_INSIGHTS_INDEX_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsCostExplorerServiceOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource_aws_cost_explorer_service_operations_api(
    XAmzTargetTagResource.AWS_INSIGHTS_INDEX_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsCostExplorerServiceOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [TagResourceAwsCostExplorerServiceOperationsApiErrorBody](amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceAwsCostExplorerServiceOperationsApiErrorBody](amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(*, body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagResourceRequestTagResource](amazon_billing_and_cost_management/models/tag_resource_request_tag_resource.py) \| [TagResourceRequestTagResourceDict](amazon_billing_and_cost_management/models/tag_resource_request_tag_resource.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody](amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody](amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 402 | <code>[SavingsplansServiceQuotaExceededException](amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to which to delete tags. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tags to delete from the resource as a list of key-value pairs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_billing_and_cost_management/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_billing_and_cost_management/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_aws_cost_explorer_service_operations_api(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceAwsCostExplorerServiceOperationsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource_aws_cost_explorer_service_operations_api(
    XAmzTargetUntagResource.AWS_INSIGHTS_INDEX_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsCostExplorerServiceOperationsApiErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource_aws_cost_explorer_service_operations_api(
    XAmzTargetUntagResource.AWS_INSIGHTS_INDEX_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsCostExplorerServiceOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UntagResourceAwsCostExplorerServiceOperationsApiErrorBody](amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceAwsCostExplorerServiceOperationsApiErrorBody](amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(*, body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UntagResourceRequestUntagResource](amazon_billing_and_cost_management/models/untag_resource_request_untag_resource.py) \| [UntagResourceRequestUntagResourceDict](amazon_billing_and_cost_management/models/untag_resource_request_untag_resource.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody](amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody](amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[SavingsplansValidationException](amazon_billing_and_cost_management/models/savingsplans_validation_exception.py)</code> |
| 404 | <code>[SavingsplansResourceNotFoundException](amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_billing_and_cost_management/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_billing_group(*, body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateBillingGroupOutput, UpdateBillingGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This updates an existing billing group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_billing_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingGroupOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateBillingGroupRequest](amazon_billing_and_cost_management/models/update_billing_group_request.py) \| [UpdateBillingGroupRequestDict](amazon_billing_and_cost_management/models/update_billing_group_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[UpdateBillingGroupOutput](amazon_billing_and_cost_management/models/update_billing_group_output.py), [UpdateBillingGroupErrorBody](amazon_billing_and_cost_management/errors/update_billing_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateBillingGroupOutput](amazon_billing_and_cost_management/models/update_billing_group_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateBillingGroupErrorBody](amazon_billing_and_cost_management/errors/update_billing_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_billing_preferences(x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateBillingPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and has its own set of supported keys. The action sets the value for each provided key; keys not present in the request are unchanged. Sharing keys (RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING, and sharing keys under CREDIT_PREFERENCE_OPTIONS) may only be set by the management account of a consolidated billing family. The credit/{creditId}/status key may be set by member accounts for credits they own, or by the management account for any credit in the family.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_billing_preferences(
    XAmzTargetUpdateBillingPreferences.AWS_BILLING_UPDATE_BILLING_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingPreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_billing_preferences(
    XAmzTargetUpdateBillingPreferences.AWS_BILLING_UPDATE_BILLING_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateBillingPreferencesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_billing_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateBillingPreferencesErrorBody](amazon_billing_and_cost_management/errors/update_billing_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateBillingPreferencesErrorBody](amazon_billing_and_cost_management/errors/update_billing_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_billing_transfer_preference(*, x_amzn_client_token: str | None = None, body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateBillingTransferPreferenceOutput, UpdateBillingTransferPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the auto billing group creation preference for a billing transfer. When the preference is enabled, Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the pricing plan that you specify, for each account that transfers its bill to the bill source account of this billing transfer. The preference applies only to billing groups that are created after you enable it. Enabling the preference requires the iam:CreateServiceLinkedRole permission. While a pricing plan is specified in an enabled preference, you can't delete that pricing plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_billing_transfer_preference()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingTransferPreferenceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingTransferPreferenceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_billing_transfer_preference()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateBillingTransferPreferenceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateBillingTransferPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[UpdateBillingTransferPreferenceRequest](amazon_billing_and_cost_management/models/update_billing_transfer_preference_request.py) \| [UpdateBillingTransferPreferenceRequestDict](amazon_billing_and_cost_management/models/update_billing_transfer_preference_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[UpdateBillingTransferPreferenceOutput](amazon_billing_and_cost_management/models/update_billing_transfer_preference_output.py), [UpdateBillingTransferPreferenceErrorBody](amazon_billing_and_cost_management/errors/update_billing_transfer_preference_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateBillingTransferPreferenceOutput](amazon_billing_and_cost_management/models/update_billing_transfer_preference_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateBillingTransferPreferenceErrorBody](amazon_billing_and_cost_management/errors/update_billing_transfer_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cost_allocation_tags_status(x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCostAllocationTagsStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't have any effect on the tag status (for example, activating the active tag).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_cost_allocation_tags_status(
    XAmzTargetUpdateCostAllocationTagsStatus.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_ALLOCATION_TAGS_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCostAllocationTagsStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_cost_allocation_tags_status(
    XAmzTargetUpdateCostAllocationTagsStatus.AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_ALLOCATION_TAGS_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCostAllocationTagsStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCostAllocationTagsStatusOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_cost_allocation_tags_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateCostAllocationTagsStatusErrorBody](amazon_billing_and_cost_management/errors/update_cost_allocation_tags_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCostAllocationTagsStatusErrorBody](amazon_billing_and_cost_management/errors/update_cost_allocation_tags_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_line_item(*, body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateCustomLineItemOutput, UpdateCustomLineItemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing custom line item in the current or previous billing period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomLineItemErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_custom_line_item()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateCustomLineItemOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCustomLineItemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateCustomLineItemRequest](amazon_billing_and_cost_management/models/update_custom_line_item_request.py) \| [UpdateCustomLineItemRequestDict](amazon_billing_and_cost_management/models/update_custom_line_item_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[UpdateCustomLineItemOutput](amazon_billing_and_cost_management/models/update_custom_line_item_output.py), [UpdateCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/update_custom_line_item_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateCustomLineItemOutput](amazon_billing_and_cost_management/models/update_custom_line_item_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCustomLineItemErrorBody](amazon_billing_and_cost_management/errors/update_custom_line_item_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_enrollment_status(x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service. If the account is a management account of an organization, this action can also be used to enroll member accounts of the organization. You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your account to access its data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_enrollment_status(
    XAmzTargetUpdateEnrollmentStatus.COST_OPTIMIZATION_HUB_SERVICE_UPDATE_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_enrollment_status(
    XAmzTargetUpdateEnrollmentStatus.COST_OPTIMIZATION_HUB_SERVICE_UPDATE_ENROLLMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnrollmentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEnrollmentStatusOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_enrollment_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateEnrollmentStatusErrorBody](amazon_billing_and_cost_management/errors/update_enrollment_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEnrollmentStatusErrorBody](amazon_billing_and_cost_management/errors/update_enrollment_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_preferences(x_amz_target: XAmzTargetUpdatePreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_preferences(
    XAmzTargetUpdatePreferences.COST_OPTIMIZATION_HUB_SERVICE_UPDATE_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_preferences(
    XAmzTargetUpdatePreferences.COST_OPTIMIZATION_HUB_SERVICE_UPDATE_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePreferencesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdatePreferencesErrorBody](amazon_billing_and_cost_management/errors/update_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePreferencesErrorBody](amazon_billing_and_cost_management/errors/update_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pricing_plan(*, body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePricingPlanOutput, UpdatePricingPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This updates an existing pricing plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePricingPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_pricing_plan()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePricingPlanOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePricingPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdatePricingPlanRequest](amazon_billing_and_cost_management/models/update_pricing_plan_request.py) \| [UpdatePricingPlanRequestDict](amazon_billing_and_cost_management/models/update_pricing_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[UpdatePricingPlanOutput](amazon_billing_and_cost_management/models/update_pricing_plan_output.py), [UpdatePricingPlanErrorBody](amazon_billing_and_cost_management/errors/update_pricing_plan_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePricingPlanOutput](amazon_billing_and_cost_management/models/update_pricing_plan_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePricingPlanErrorBody](amazon_billing_and_cost_management/errors/update_pricing_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pricing_rule(*, body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePricingRuleOutput, UpdatePricingRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing pricing rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePricingRuleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_pricing_rule()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePricingRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePricingRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdatePricingRuleRequest](amazon_billing_and_cost_management/models/update_pricing_rule_request.py) \| [UpdatePricingRuleRequestDict](amazon_billing_and_cost_management/models/update_pricing_rule_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[UpdatePricingRuleOutput](amazon_billing_and_cost_management/models/update_pricing_rule_output.py), [UpdatePricingRuleErrorBody](amazon_billing_and_cost_management/errors/update_pricing_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePricingRuleOutput](amazon_billing_and_cost_management/models/update_pricing_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePricingRuleErrorBody](amazon_billing_and_cost_management/errors/update_pricing_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 409 | <code>[BillingconductorConflictException](amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_procurement_portal_preference_status(x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProcurementPortalPreferenceStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Updates the status of a procurement portal preference, including the activation state of e-invoice delivery and purchase order retrieval features.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_procurement_portal_preference_status(
    XAmzTargetUpdateProcurementPortalPreferenceStatus.INVOICING_UPDATE_PROCUREMENT_PORTAL_PREFERENCE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProcurementPortalPreferenceStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_procurement_portal_preference_status(
    XAmzTargetUpdateProcurementPortalPreferenceStatus.INVOICING_UPDATE_PROCUREMENT_PORTAL_PREFERENCE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProcurementPortalPreferenceStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_procurement_portal_preference_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateProcurementPortalPreferenceStatusErrorBody](amazon_billing_and_cost_management/errors/update_procurement_portal_preference_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProcurementPortalPreferenceStatusErrorBody](amazon_billing_and_cost_management/errors/update_procurement_portal_preference_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upgrade_account_plan(x_amz_target: XAmzTargetUpgradeAccountPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpgradeAccountPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The account plan type for the Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upgrade_account_plan(
    XAmzTargetUpgradeAccountPlan.AWS_FREE_TIER_SERVICE_UPGRADE_ACCOUNT_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeAccountPlanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upgrade_account_plan(
    XAmzTargetUpgradeAccountPlan.AWS_FREE_TIER_SERVICE_UPGRADE_ACCOUNT_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpgradeAccountPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpgradeAccountPlanOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_upgrade_account_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpgradeAccountPlanErrorBody](amazon_billing_and_cost_management/errors/upgrade_account_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpgradeAccountPlanErrorBody](amazon_billing_and_cost_management/errors/upgrade_account_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_procurement_portal_validation(x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyProcurementPortalValidationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Submits a validation code to complete the validation of a procurement portal preference. Use this operation after calling SendProcurementPortalValidation to confirm ownership and connectivity of the configured procurement portal endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify_procurement_portal_validation(
    XAmzTargetVerifyProcurementPortalValidation.INVOICING_VERIFY_PROCUREMENT_PORTAL_VALIDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyProcurementPortalValidationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify_procurement_portal_validation(
    XAmzTargetVerifyProcurementPortalValidation.INVOICING_VERIFY_PROCUREMENT_PORTAL_VALIDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyProcurementPortalValidationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyProcurementPortalValidationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_verify_procurement_portal_validation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [VerifyProcurementPortalValidationErrorBody](amazon_billing_and_cost_management/errors/verify_procurement_portal_validation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyProcurementPortalValidationErrorBody](amazon_billing_and_cost_management/errors/verify_procurement_portal_validation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProcurementPortalPreferenceApi

> Source: [ProcurementPortalPreferenceApi](amazon_billing_and_cost_management/apis/procurement_portal_preference_api.py)

<details>
<summary><code>def create_procurement_portal_preference(x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProcurementPortalPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Creates a procurement portal preference configuration for e-invoice delivery and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how purchase orders are retrieved.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.procurement_portal_preference_api.with_raw_response.create_procurement_portal_preference(
    XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApi.INVOICING_CREATE_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProcurementPortalPreferenceErrorBody
```

**Async**

```python
result = await async_client.procurement_portal_preference_api.with_raw_response.create_procurement_portal_preference(
    XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApi.INVOICING_CREATE_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProcurementPortalPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_procurement_portal_preference_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/create_procurement_portal_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/create_procurement_portal_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_procurement_portal_preference(x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProcurementPortalPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Deletes an existing procurement portal preference. This action cannot be undone. Active e-invoice delivery and PO retrieval configurations will be terminated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.procurement_portal_preference_api.with_raw_response.delete_procurement_portal_preference(
    XAmzTargetDeleteProcurementPortalPreference.INVOICING_DELETE_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProcurementPortalPreferenceErrorBody
```

**Async**

```python
result = await async_client.procurement_portal_preference_api.with_raw_response.delete_procurement_portal_preference(
    XAmzTargetDeleteProcurementPortalPreference.INVOICING_DELETE_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProcurementPortalPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProcurementPortalPreferenceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_procurement_portal_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/delete_procurement_portal_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/delete_procurement_portal_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_procurement_portal_preference(x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProcurementPortalPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Retrieves the details of a specific procurement portal preference configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.procurement_portal_preference_api.with_raw_response.get_procurement_portal_preference(
    XAmzTargetGetProcurementPortalPreference.INVOICING_GET_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProcurementPortalPreferenceErrorBody
```

**Async**

```python
result = await async_client.procurement_portal_preference_api.with_raw_response.get_procurement_portal_preference(
    XAmzTargetGetProcurementPortalPreference.INVOICING_GET_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProcurementPortalPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProcurementPortalPreferenceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_procurement_portal_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/get_procurement_portal_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/get_procurement_portal_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_procurement_portal_preferences(x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProcurementPortalPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Retrieves a list of procurement portal preferences associated with the Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.procurement_portal_preference_api.with_raw_response.list_procurement_portal_preferences(
    XAmzTargetListProcurementPortalPreferences.INVOICING_LIST_PROCUREMENT_PORTAL_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalPreferencesErrorBody
```

**Async**

```python
result = await async_client.procurement_portal_preference_api.with_raw_response.list_procurement_portal_preferences(
    XAmzTargetListProcurementPortalPreferences.INVOICING_LIST_PROCUREMENT_PORTAL_PREFERENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProcurementPortalPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProcurementPortalPreferencesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portal_preferences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListProcurementPortalPreferencesErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portal_preferences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProcurementPortalPreferencesErrorBody](amazon_billing_and_cost_management/errors/list_procurement_portal_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_procurement_portal_preference(x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutProcurementPortalPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This feature API is subject to changing at any time. For more information, see the Amazon Web Services Service Terms (Betas and Previews). Updates an existing procurement portal preference configuration. This operation can modify settings for e-invoice delivery and purchase order retrieval.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.procurement_portal_preference_api.with_raw_response.put_procurement_portal_preference(
    XAmzTargetPutProcurementPortalPreference.INVOICING_PUT_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutProcurementPortalPreferenceErrorBody
```

**Async**

```python
result = await async_client.procurement_portal_preference_api.with_raw_response.put_procurement_portal_preference(
    XAmzTargetPutProcurementPortalPreference.INVOICING_PUT_PROCUREMENT_PORTAL_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutProcurementPortalPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutProcurementPortalPreferenceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_put_procurement_portal_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [PutProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/put_procurement_portal_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutProcurementPortalPreferenceErrorBody](amazon_billing_and_cost_management/errors/put_procurement_portal_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Recommendations

> Source: [Recommendations](amazon_billing_and_cost_management/apis/recommendations.py)

<details>
<summary><code>def get_recommendation(x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns both the current and recommended resource configuration and the estimated cost impact for a recommendation. The recommendationId is only valid for up to a maximum of 24 hours as recommendations are refreshed daily. To retrieve the recommendationId, use the ListRecommendations API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recommendations.with_raw_response.get_recommendation(
    XAmzTargetAwsCostExplorerServiceRecommendationsApi.COST_OPTIMIZATION_HUB_SERVICE_GET_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationErrorBody
```

**Async**

```python
result = await async_client.recommendations.with_raw_response.get_recommendation(
    XAmzTargetAwsCostExplorerServiceRecommendationsApi.COST_OPTIMIZATION_HUB_SERVICE_GET_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_recommendations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_recommendation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reservation_purchase_recommendation(x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetReservationPurchaseRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs. Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing. Amazon Web Services generates your recommendations by identifying your On-Demand usage during a specific time period and collecting your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories, it simulates every combination of reservations in each category of usage to identify the best number of each type of Reserved Instance (RI) to purchase to maximize your estimated savings. For example, Amazon Web Services automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon) Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This way, you can purchase any instance size that you want. For this example, your RI recommendation is

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recommendations.with_raw_response.get_reservation_purchase_recommendation(
    XAmzTargetGetReservationPurchaseRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_PURCHASE_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationPurchaseRecommendationErrorBody
```

**Async**

```python
result = await async_client.recommendations.with_raw_response.get_reservation_purchase_recommendation(
    XAmzTargetGetReservationPurchaseRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_RESERVATION_PURCHASE_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReservationPurchaseRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetReservationPurchaseRecommendationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_purchase_recommendation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetReservationPurchaseRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_reservation_purchase_recommendation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetReservationPurchaseRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_reservation_purchase_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rightsizing_recommendation(x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRightsizingRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances. Recommendations are generated to either downsize or terminate instances, along with providing savings detail and metrics. For more information about calculation and function, see Optimizing Your Cost with Rightsizing Recommendations in the Billing and Cost Management User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recommendations.with_raw_response.get_rightsizing_recommendation(
    XAmzTargetGetRightsizingRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_RIGHTSIZING_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRightsizingRecommendationErrorBody
```

**Async**

```python
result = await async_client.recommendations.with_raw_response.get_rightsizing_recommendation(
    XAmzTargetGetRightsizingRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_RIGHTSIZING_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRightsizingRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRightsizingRecommendationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_rightsizing_recommendation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetRightsizingRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_rightsizing_recommendation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRightsizingRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_rightsizing_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_savings_plans_purchase_recommendation(x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSavingsPlansPurchaseRecommendationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the Savings Plans recommendations for your account. First use StartSavingsPlansPurchaseRecommendationGeneration to generate a new set of recommendations, and then use GetSavingsPlansPurchaseRecommendation to retrieve them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recommendations.with_raw_response.get_savings_plans_purchase_recommendation(
    XAmzTargetGetSavingsPlansPurchaseRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_PURCHASE_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansPurchaseRecommendationErrorBody
```

**Async**

```python
result = await async_client.recommendations.with_raw_response.get_savings_plans_purchase_recommendation(
    XAmzTargetGetSavingsPlansPurchaseRecommendation.AWS_INSIGHTS_INDEX_SERVICE_GET_SAVINGS_PLANS_PURCHASE_RECOMMENDATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSavingsPlansPurchaseRecommendationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_purchase_recommendation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetSavingsPlansPurchaseRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_purchase_recommendation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSavingsPlansPurchaseRecommendationErrorBody](amazon_billing_and_cost_management/errors/get_savings_plans_purchase_recommendation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_recommendations(x_amz_target: XAmzTargetListRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRecommendationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of recommendations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.recommendations.with_raw_response.list_recommendations(
    XAmzTargetListRecommendations.COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendationsErrorBody
```

**Async**

```python
result = await async_client.recommendations.with_raw_response.list_recommendations(
    XAmzTargetListRecommendations.COST_OPTIMIZATION_HUB_SERVICE_LIST_RECOMMENDATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecommendationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRecommendationsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommendations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListRecommendationsErrorBody](amazon_billing_and_cost_management/errors/list_recommendations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRecommendationsErrorBody](amazon_billing_and_cost_management/errors/list_recommendations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReportDefinitionApi

> Source: [ReportDefinitionApi](amazon_billing_and_cost_management/apis/report_definition_api.py)

<details>
<summary><code>def delete_report_definition(x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteReportDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified report. Any tags associated with the report are also deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.report_definition_api.with_raw_response.delete_report_definition(
    XAmzTargetAwsCostExplorerServiceReportDefinitionApi.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DELETE_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReportDefinitionErrorBody
```

**Async**

```python
result = await async_client.report_definition_api.with_raw_response.delete_report_definition(
    XAmzTargetAwsCostExplorerServiceReportDefinitionApi.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DELETE_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReportDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_report_definition_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/delete_report_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/delete_report_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_report_definitions(x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReportDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Amazon Web Services Cost and Usage Report available to this account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.report_definition_api.with_raw_response.describe_report_definitions(
    XAmzTargetDescribeReportDefinitions.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DESCRIBE_REPORT_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReportDefinitionsErrorBody
```

**Async**

```python
result = await async_client.report_definition_api.with_raw_response.describe_report_definitions(
    XAmzTargetDescribeReportDefinitions.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DESCRIBE_REPORT_DEFINITIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReportDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReportDefinitionsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_report_definitions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeReportDefinitionsErrorBody](amazon_billing_and_cost_management/errors/describe_report_definitions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReportDefinitionsErrorBody](amazon_billing_and_cost_management/errors/describe_report_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_report_definition(x_amz_target: XAmzTargetModifyReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyReportDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to programmatically update your report preferences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.report_definition_api.with_raw_response.modify_report_definition(
    XAmzTargetModifyReportDefinition.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_MODIFY_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReportDefinitionErrorBody
```

**Async**

```python
result = await async_client.report_definition_api.with_raw_response.modify_report_definition(
    XAmzTargetModifyReportDefinition.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_MODIFY_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyReportDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyReportDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_modify_report_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ModifyReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/modify_report_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/modify_report_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_report_definition(x_amz_target: XAmzTargetPutReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutReportDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new report using the description that you provide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.report_definition_api.with_raw_response.put_report_definition(
    XAmzTargetPutReportDefinition.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_PUT_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutReportDefinitionErrorBody
```

**Async**

```python
result = await async_client.report_definition_api.with_raw_response.put_report_definition(
    XAmzTargetPutReportDefinition.AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_PUT_REPORT_DEFINITION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutReportDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutReportDefinitionOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_put_report_definition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [PutReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/put_report_definition_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutReportDefinitionErrorBody](amazon_billing_and_cost_management/errors/put_report_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ScheduledReportApi

> Source: [ScheduledReportApi](amazon_billing_and_cost_management/apis/scheduled_report_api.py)

<details>
<summary><code>def create_scheduled_report(x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateScheduledReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.create_scheduled_report(
    XAmzTargetAwsCostExplorerServiceScheduledReportApi.AWSBCM_DASHBOARDS_SERVICE_CREATE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledReportErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.create_scheduled_report(
    XAmzTargetAwsCostExplorerServiceScheduledReportApi.AWSBCM_DASHBOARDS_SERVICE_CREATE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateScheduledReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_scheduled_report_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateScheduledReportErrorBody](amazon_billing_and_cost_management/errors/create_scheduled_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateScheduledReportErrorBody](amazon_billing_and_cost_management/errors/create_scheduled_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_scheduled_report(x_amz_target: XAmzTargetDeleteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteScheduledReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified scheduled report. This is an irreversible operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.delete_scheduled_report(
    XAmzTargetDeleteScheduledReport.AWSBCM_DASHBOARDS_SERVICE_DELETE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledReportErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.delete_scheduled_report(
    XAmzTargetDeleteScheduledReport.AWSBCM_DASHBOARDS_SERVICE_DELETE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteScheduledReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteScheduledReportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_scheduled_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteScheduledReportErrorBody](amazon_billing_and_cost_management/errors/delete_scheduled_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteScheduledReportErrorBody](amazon_billing_and_cost_management/errors/delete_scheduled_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_scheduled_report(x_amz_target: XAmzTargetExecuteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ExecuteScheduledReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report must be in ENABLED state. Calling this operation on a DISABLED scheduled report returns a ValidationException. If a clientToken is provided, the service uses it for idempotency. Requests with the same client token will not trigger a new execution within the same minute.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.execute_scheduled_report(
    XAmzTargetExecuteScheduledReport.AWSBCM_DASHBOARDS_SERVICE_EXECUTE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteScheduledReportErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.execute_scheduled_report(
    XAmzTargetExecuteScheduledReport.AWSBCM_DASHBOARDS_SERVICE_EXECUTE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteScheduledReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetExecuteScheduledReportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_execute_scheduled_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ExecuteScheduledReportErrorBody](amazon_billing_and_cost_management/errors/execute_scheduled_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ExecuteScheduledReportErrorBody](amazon_billing_and_cost_management/errors/execute_scheduled_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_scheduled_report(x_amz_target: XAmzTargetGetScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetScheduledReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration and metadata of a specified scheduled report.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.get_scheduled_report(
    XAmzTargetGetScheduledReport.AWSBCM_DASHBOARDS_SERVICE_GET_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledReportErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.get_scheduled_report(
    XAmzTargetGetScheduledReport.AWSBCM_DASHBOARDS_SERVICE_GET_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetScheduledReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetScheduledReportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_scheduled_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetScheduledReportErrorBody](amazon_billing_and_cost_management/errors/get_scheduled_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetScheduledReportErrorBody](amazon_billing_and_cost_management/errors/get_scheduled_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_scheduled_reports(x_amz_target: XAmzTargetListScheduledReportsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListScheduledReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of scheduled reports in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.list_scheduled_reports(
    XAmzTargetListScheduledReports.AWSBCM_DASHBOARDS_SERVICE_LIST_SCHEDULED_REPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledReportsErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.list_scheduled_reports(
    XAmzTargetListScheduledReports.AWSBCM_DASHBOARDS_SERVICE_LIST_SCHEDULED_REPORTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListScheduledReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListScheduledReportsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_scheduled_reports.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListScheduledReportsErrorBody](amazon_billing_and_cost_management/errors/list_scheduled_reports_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListScheduledReportsErrorBody](amazon_billing_and_cost_management/errors/list_scheduled_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_scheduled_report(x_amz_target: XAmzTargetUpdateScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateScheduledReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing scheduled report's properties, including its name, description, schedule configuration, and widget settings. Only the parameters included in the request are updated; all other properties remain unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.scheduled_report_api.with_raw_response.update_scheduled_report(
    XAmzTargetUpdateScheduledReport.AWSBCM_DASHBOARDS_SERVICE_UPDATE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledReportErrorBody
```

**Async**

```python
result = await async_client.scheduled_report_api.with_raw_response.update_scheduled_report(
    XAmzTargetUpdateScheduledReport.AWSBCM_DASHBOARDS_SERVICE_UPDATE_SCHEDULED_REPORT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateScheduledReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateScheduledReportOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_scheduled_report.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateScheduledReportErrorBody](amazon_billing_and_cost_management/errors/update_scheduled_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateScheduledReportErrorBody](amazon_billing_and_cost_management/errors/update_scheduled_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SourceView

> Source: [SourceView](amazon_billing_and_cost_management/apis/source_view.py)

<details>
<summary><code>def associate_source_views(x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateSourceViewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates one or more source billing views with an existing billing view. This allows creating aggregate billing views that combine data from multiple sources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_view.with_raw_response.associate_source_views(
    XAmzTargetAwsCostExplorerServiceSourceViewApi.AWS_BILLING_ASSOCIATE_SOURCE_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSourceViewsErrorBody
```

**Async**

```python
result = await async_client.source_view.with_raw_response.associate_source_views(
    XAmzTargetAwsCostExplorerServiceSourceViewApi.AWS_BILLING_ASSOCIATE_SOURCE_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSourceViewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_source_view_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [AssociateSourceViewsErrorBody](amazon_billing_and_cost_management/errors/associate_source_views_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateSourceViewsErrorBody](amazon_billing_and_cost_management/errors/associate_source_views_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_source_views(x_amz_target: XAmzTargetDisassociateSourceViewsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateSourceViewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between one or more source billing views and an existing billing view. This allows modifying the composition of aggregate billing views.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_view.with_raw_response.disassociate_source_views(
    XAmzTargetDisassociateSourceViews.AWS_BILLING_DISASSOCIATE_SOURCE_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSourceViewsErrorBody
```

**Async**

```python
result = await async_client.source_view.with_raw_response.disassociate_source_views(
    XAmzTargetDisassociateSourceViews.AWS_BILLING_DISASSOCIATE_SOURCE_VIEWS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateSourceViewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateSourceViewsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_disassociate_source_views.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DisassociateSourceViewsErrorBody](amazon_billing_and_cost_management/errors/disassociate_source_views_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateSourceViewsErrorBody](amazon_billing_and_cost_management/errors/disassociate_source_views_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_source_views_for_billing_view(x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSourceViewsForBillingViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the source views (managed Amazon Web Services billing views) associated with the billing view.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.source_view.with_raw_response.list_source_views_for_billing_view(
    XAmzTargetListSourceViewsForBillingView.AWS_BILLING_LIST_SOURCE_VIEWS_FOR_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceViewsForBillingViewErrorBody
```

**Async**

```python
result = await async_client.source_view.with_raw_response.list_source_views_for_billing_view(
    XAmzTargetListSourceViewsForBillingView.AWS_BILLING_LIST_SOURCE_VIEWS_FOR_BILLING_VIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceViewsForBillingViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSourceViewsForBillingViewOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_source_views_for_billing_view.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListSourceViewsForBillingViewErrorBody](amazon_billing_and_cost_management/errors/list_source_views_for_billing_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSourceViewsForBillingViewErrorBody](amazon_billing_and_cost_management/errors/list_source_views_for_billing_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriberApi

> Source: [SubscriberApi](amazon_billing_and_cost_management/apis/subscriber_api.py)

<details>
<summary><code>def create_subscriber(x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateSubscriberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscriber. You must create the associated budget and notification before you create the subscriber.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriber_api.with_raw_response.create_subscriber(
    XAmzTargetAwsCostExplorerServiceSubscriberApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriberErrorBody
```

**Async**

```python
result = await async_client.subscriber_api.with_raw_response.create_subscriber(
    XAmzTargetAwsCostExplorerServiceSubscriberApi.AWS_BUDGET_SERVICE_GATEWAY_CREATE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_subscriber_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateSubscriberErrorBody](amazon_billing_and_cost_management/errors/create_subscriber_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateSubscriberErrorBody](amazon_billing_and_cost_management/errors/create_subscriber_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 405, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subscriber(x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSubscriberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subscriber. Deleting the last subscriber to a notification also deletes the notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriber_api.with_raw_response.delete_subscriber(
    XAmzTargetDeleteSubscriber.AWS_BUDGET_SERVICE_GATEWAY_DELETE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriberErrorBody
```

**Async**

```python
result = await async_client.subscriber_api.with_raw_response.delete_subscriber(
    XAmzTargetDeleteSubscriber.AWS_BUDGET_SERVICE_GATEWAY_DELETE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSubscriberOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_subscriber.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteSubscriberErrorBody](amazon_billing_and_cost_management/errors/delete_subscriber_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSubscriberErrorBody](amazon_billing_and_cost_management/errors/delete_subscriber_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_subscribers_for_notification(x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSubscribersForNotificationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the subscribers that are associated with a notification.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriber_api.with_raw_response.describe_subscribers_for_notification(
    XAmzTargetDescribeSubscribersForNotification.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_SUBSCRIBERS_FOR_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubscribersForNotificationErrorBody
```

**Async**

```python
result = await async_client.subscriber_api.with_raw_response.describe_subscribers_for_notification(
    XAmzTargetDescribeSubscribersForNotification.AWS_BUDGET_SERVICE_GATEWAY_DESCRIBE_SUBSCRIBERS_FOR_NOTIFICATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSubscribersForNotificationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSubscribersForNotificationOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_describe_subscribers_for_notification.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DescribeSubscribersForNotificationErrorBody](amazon_billing_and_cost_management/errors/describe_subscribers_for_notification_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSubscribersForNotificationErrorBody](amazon_billing_and_cost_management/errors/describe_subscribers_for_notification_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscriber(x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateSubscriberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a subscriber.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriber_api.with_raw_response.update_subscriber(
    XAmzTargetUpdateSubscriber.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriberErrorBody
```

**Async**

```python
result = await async_client.subscriber_api.with_raw_response.update_subscriber(
    XAmzTargetUpdateSubscriber.AWS_BUDGET_SERVICE_GATEWAY_UPDATE_SUBSCRIBER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateSubscriberOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_subscriber.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateSubscriberErrorBody](amazon_billing_and_cost_management/errors/update_subscriber_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateSubscriberErrorBody](amazon_billing_and_cost_management/errors/update_subscriber_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_billing_and_cost_management/apis/tags.py)

<details>
<summary><code>def get_tags(x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queries for available tag keys and tag values for a specified period. You can search the tag values for an arbitrary string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.get_tags(
    XAmzTargetAwsCostExplorerServiceTagsApi.AWS_INSIGHTS_INDEX_SERVICE_GET_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.get_tags(
    XAmzTargetAwsCostExplorerServiceTagsApi.AWS_INSIGHTS_INDEX_SERVICE_GET_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceTagsApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetTagsErrorBody](amazon_billing_and_cost_management/errors/get_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTagsErrorBody](amazon_billing_and_cost_management/errors/get_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_cost_allocation_tags(x_amz_target: XAmzTargetListCostAllocationTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCostAllocationTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of cost allocation tags. All inputs in the API are optional and serve as filters. By default, all cost allocation tags are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_cost_allocation_tags(
    XAmzTargetListCostAllocationTags.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostAllocationTagsErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_cost_allocation_tags(
    XAmzTargetListCostAllocationTags.AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_ALLOCATION_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCostAllocationTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCostAllocationTagsOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_allocation_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListCostAllocationTagsErrorBody](amazon_billing_and_cost_management/errors/list_cost_allocation_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCostAllocationTagsErrorBody](amazon_billing_and_cost_management/errors/list_cost_allocation_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_INSIGHTS_INDEX_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_INSIGHTS_INDEX_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_billing_and_cost_management/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_billing_and_cost_management/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_aws_cost_explorer_service_tags_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BillingconductorListTagsForResourceResponse, ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list the tags for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource_aws_cost_explorer_service_tags_api("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BillingconductorListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource_aws_cost_explorer_service_tags_api(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BillingconductorListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) that identifies the resource to list the tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;[BillingconductorListTagsForResourceResponse](amazon_billing_and_cost_management/models/billingconductor_list_tags_for_resource_response.py), [ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody](amazon_billing_and_cost_management/errors/list_tags_for_resource_aws_cost_explorer_service_tags_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BillingconductorListTagsForResourceResponse](amazon_billing_and_cost_management/models/billingconductor_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody](amazon_billing_and_cost_management/errors/list_tags_for_resource_aws_cost_explorer_service_tags_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource are not specified in the request parameters, they are not changed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to which to add tags. |
| <code>body</code> | <code>[TagsRequest](amazon_billing_and_cost_management/models/tags_request.py) \| [TagsRequestDict](amazon_billing_and_cost_management/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResource2ErrorBody](amazon_billing_and_cost_management/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_billing_and_cost_management/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource2("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource2("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource to which to delete tags. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tags to delete from the resource as a list of key-value pairs. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResource2ErrorBody](amazon_billing_and_cost_management/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_billing_and_cost_management/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BillingconductorValidationException](amazon_billing_and_cost_management/models/billingconductor_validation_exception.py)</code> |
| 403 | <code>[BillingconductorAccessDeniedException](amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py)</code> |
| 404 | <code>[BillingconductorResourceNotFoundException](amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py)</code> |
| 429 | <code>[BillingconductorThrottlingException](amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py)</code> |
| 500 | <code>[BillingconductorInternalServerException](amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WorkloadEstimate

> Source: [WorkloadEstimate](amazon_billing_and_cost_management/apis/workload_estimate.py)

<details>
<summary><code>def create_workload_estimate(x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateWorkloadEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new workload estimate to model costs for a specific workload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate.with_raw_response.create_workload_estimate(
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateApi.AWSBCM_PRICING_CALCULATOR_CREATE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkloadEstimateErrorBody
```

**Async**

```python
result = await async_client.workload_estimate.with_raw_response.create_workload_estimate(
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateApi.AWSBCM_PRICING_CALCULATOR_CREATE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkloadEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_workload_estimate_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [CreateWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/create_workload_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/create_workload_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workload_estimate(x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteWorkloadEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing workload estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate.with_raw_response.delete_workload_estimate(
    XAmzTargetDeleteWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_DELETE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkloadEstimateErrorBody
```

**Async**

```python
result = await async_client.workload_estimate.with_raw_response.delete_workload_estimate(
    XAmzTargetDeleteWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_DELETE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkloadEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteWorkloadEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_delete_workload_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [DeleteWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/delete_workload_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/delete_workload_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workload_estimate(x_amz_target: XAmzTargetGetWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetWorkloadEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details of a specific workload estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate.with_raw_response.get_workload_estimate(
    XAmzTargetGetWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_GET_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEstimateErrorBody
```

**Async**

```python
result = await async_client.workload_estimate.with_raw_response.get_workload_estimate(
    XAmzTargetGetWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_GET_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkloadEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetWorkloadEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_get_workload_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [GetWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/get_workload_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/get_workload_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workload_estimates(x_amz_target: XAmzTargetListWorkloadEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListWorkloadEstimatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all workload estimates for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate.with_raw_response.list_workload_estimates(
    XAmzTargetListWorkloadEstimates.AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadEstimatesErrorBody
```

**Async**

```python
result = await async_client.workload_estimate.with_raw_response.list_workload_estimates(
    XAmzTargetListWorkloadEstimates.AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadEstimatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWorkloadEstimatesOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_workload_estimates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListWorkloadEstimatesErrorBody](amazon_billing_and_cost_management/errors/list_workload_estimates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListWorkloadEstimatesErrorBody](amazon_billing_and_cost_management/errors/list_workload_estimates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workload_estimate(x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateWorkloadEstimateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing workload estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate.with_raw_response.update_workload_estimate(
    XAmzTargetUpdateWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_UPDATE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkloadEstimateErrorBody
```

**Async**

```python
result = await async_client.workload_estimate.with_raw_response.update_workload_estimate(
    XAmzTargetUpdateWorkloadEstimate.AWSBCM_PRICING_CALCULATOR_UPDATE_WORKLOAD_ESTIMATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkloadEstimateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateWorkloadEstimateOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_update_workload_estimate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [UpdateWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/update_workload_estimate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateWorkloadEstimateErrorBody](amazon_billing_and_cost_management/errors/update_workload_estimate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WorkloadEstimateUsage

> Source: [WorkloadEstimateUsage](amazon_billing_and_cost_management/apis/workload_estimate_usage.py)

<details>
<summary><code>def batch_create_workload_estimate_usage(x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchCreateWorkloadEstimateUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Amazon Web Services service usage that you want to model in a Workload Estimate. The BatchCreateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateWorkloadEstimateUsage in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate_usage.with_raw_response.batch_create_workload_estimate_usage(
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_WORKLOAD_ESTIMATE_USAGE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateWorkloadEstimateUsageErrorBody
```

**Async**

```python
result = await async_client.workload_estimate_usage.with_raw_response.batch_create_workload_estimate_usage(
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApi.AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_WORKLOAD_ESTIMATE_USAGE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateWorkloadEstimateUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_workload_estimate_usage_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchCreateWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_create_workload_estimate_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchCreateWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_create_workload_estimate_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_workload_estimate_usage(x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteWorkloadEstimateUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete usage that you have created in a Workload estimate. You can only delete usage that you had added and cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see BatchUpdateWorkloadEstimateUsage. The BatchDeleteWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:DeleteWorkloadEstimateUsage in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate_usage.with_raw_response.batch_delete_workload_estimate_usage(
    XAmzTargetBatchDeleteWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteWorkloadEstimateUsageErrorBody
```

**Async**

```python
result = await async_client.workload_estimate_usage.with_raw_response.batch_delete_workload_estimate_usage(
    XAmzTargetBatchDeleteWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteWorkloadEstimateUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_workload_estimate_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchDeleteWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_delete_workload_estimate_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_delete_workload_estimate_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_update_workload_estimate_usage(x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchUpdateWorkloadEstimateUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update a newly added or existing usage lines. You can update the usage amounts and usage group based on a usage ID and a Workload estimate ID. The BatchUpdateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission bcm-pricing-calculator:UpdateWorkloadEstimateUsage in your policies.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate_usage.with_raw_response.batch_update_workload_estimate_usage(
    XAmzTargetBatchUpdateWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateWorkloadEstimateUsageErrorBody
```

**Async**

```python
result = await async_client.workload_estimate_usage.with_raw_response.batch_update_workload_estimate_usage(
    XAmzTargetBatchUpdateWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchUpdateWorkloadEstimateUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_workload_estimate_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [BatchUpdateWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_update_workload_estimate_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchUpdateWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/batch_update_workload_estimate_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workload_estimate_usage(x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListWorkloadEstimateUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the usage associated with a workload estimate.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workload_estimate_usage.with_raw_response.list_workload_estimate_usage(
    XAmzTargetListWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadEstimateUsageErrorBody
```

**Async**

```python
result = await async_client.workload_estimate_usage.with_raw_response.list_workload_estimate_usage(
    XAmzTargetListWorkloadEstimateUsage.AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATE_USAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkloadEstimateUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWorkloadEstimateUsageOrStr](amazon_billing_and_cost_management/models/enums/x_amz_target_list_workload_estimate_usage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_billing_and_cost_management/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_billing_and_cost_management/core/results.py)&#91;None, [ListWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/list_workload_estimate_usage_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListWorkloadEstimateUsageErrorBody](amazon_billing_and_cost_management/errors/list_workload_estimate_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_billing_and_cost_management/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

