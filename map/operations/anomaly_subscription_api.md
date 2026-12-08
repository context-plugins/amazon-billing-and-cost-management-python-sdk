<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnomalySubscriptionApi — operations

Accessor: `client.anomaly_subscription_api` · Source: `amazon_billing_and_cost_management/apis/anomaly_subscription_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.anomaly_subscription_api.create_anomaly_subscription2

- **Route**: `POST /#CreateAnomalySubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_anomaly_subscription2(x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAnomalySubscription2ErrorBody]`
- **Error**: `CreateAnomalySubscription2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAnomalySubscriptionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_create_anomaly_subscription.py` |
| `CreateAnomalySubscription2ErrorBody` | `amazon_billing_and_cost_management/errors/create_anomaly_subscription2_error.py` |

### client.anomaly_subscription_api.delete_anomaly_subscription

- **Route**: `POST /#DeleteAnomalySubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_anomaly_subscription(x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAnomalySubscriptionErrorBody]`
- **Error**: `DeleteAnomalySubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAnomalySubscriptionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_anomaly_subscription.py` |
| `DeleteAnomalySubscriptionErrorBody` | `amazon_billing_and_cost_management/errors/delete_anomaly_subscription_error.py` |

### client.anomaly_subscription_api.get_anomaly_subscriptions

- **Route**: `POST /#GetAnomalySubscriptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_anomaly_subscriptions(x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAnomalySubscriptionsErrorBody]`
- **Error**: `GetAnomalySubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAnomalySubscriptionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomaly_subscriptions.py` |
| `GetAnomalySubscriptionsErrorBody` | `amazon_billing_and_cost_management/errors/get_anomaly_subscriptions_error.py` |

### client.anomaly_subscription_api.update_anomaly_subscription

- **Route**: `POST /#UpdateAnomalySubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_anomaly_subscription(x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAnomalySubscriptionErrorBody]`
- **Error**: `UpdateAnomalySubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAnomalySubscriptionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_anomaly_subscription.py` |
| `UpdateAnomalySubscriptionErrorBody` | `amazon_billing_and_cost_management/errors/update_anomaly_subscription_error.py` |

