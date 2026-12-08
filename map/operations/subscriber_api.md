<!-- Generated file — do not edit; regenerated with the SDK. -->

# SubscriberApi — operations

Accessor: `client.subscriber_api` · Source: `amazon_billing_and_cost_management/apis/subscriber_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.subscriber_api.create_subscriber

- **Route**: `POST /#CreateSubscriber`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def create_subscriber(x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSubscriberErrorBody]`
- **Error**: `CreateSubscriberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 405, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_subscriber_api.py` |
| `CreateSubscriberErrorBody` | `amazon_billing_and_cost_management/errors/create_subscriber_error.py` |

### client.subscriber_api.delete_subscriber

- **Route**: `POST /#DeleteSubscriber`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def delete_subscriber(x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSubscriberErrorBody]`
- **Error**: `DeleteSubscriberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteSubscriberOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_subscriber.py` |
| `DeleteSubscriberErrorBody` | `amazon_billing_and_cost_management/errors/delete_subscriber_error.py` |

### client.subscriber_api.describe_subscribers_for_notification

- **Route**: `POST /#DescribeSubscribersForNotification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_subscribers_for_notification(x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSubscribersForNotificationErrorBody]`
- **Error**: `DescribeSubscribersForNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeSubscribersForNotificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_subscribers_for_notification.py` |
| `DescribeSubscribersForNotificationErrorBody` | `amazon_billing_and_cost_management/errors/describe_subscribers_for_notification_error.py` |

### client.subscriber_api.update_subscriber

- **Route**: `POST /#UpdateSubscriber`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def update_subscriber(x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSubscriberErrorBody]`
- **Error**: `UpdateSubscriberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateSubscriberOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_subscriber.py` |
| `UpdateSubscriberErrorBody` | `amazon_billing_and_cost_management/errors/update_subscriber_error.py` |

