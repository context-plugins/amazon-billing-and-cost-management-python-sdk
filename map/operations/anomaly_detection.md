<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnomalyDetection — operations

Accessor: `client.anomaly_detection` · Source: `amazon_billing_and_cost_management/apis/anomaly_detection.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.anomaly_detection.create_anomaly_monitor

- **Route**: `POST /#CreateAnomalyMonitor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_anomaly_monitor(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAnomalyMonitorErrorBody]`
- **Error**: `CreateAnomalyMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target.py` |
| `CreateAnomalyMonitorErrorBody` | `amazon_billing_and_cost_management/errors/create_anomaly_monitor_error.py` |

### client.anomaly_detection.create_anomaly_subscription

- **Route**: `POST /#CreateAnomalySubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_anomaly_subscription(x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAnomalySubscriptionErrorBody]`
- **Error**: `CreateAnomalySubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAnomalySubscriptionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_create_anomaly_subscription.py` |
| `CreateAnomalySubscriptionErrorBody` | `amazon_billing_and_cost_management/errors/create_anomaly_subscription_error.py` |

### client.anomaly_detection.get_anomalies

- **Route**: `POST /#GetAnomalies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_anomalies(x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAnomaliesErrorBody]`
- **Error**: `GetAnomaliesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAnomaliesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomalies.py` |
| `GetAnomaliesErrorBody` | `amazon_billing_and_cost_management/errors/get_anomalies_error.py` |

