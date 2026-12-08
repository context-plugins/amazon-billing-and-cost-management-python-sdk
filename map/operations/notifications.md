<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notifications — operations

Accessor: `client.notifications` · Source: `amazon_billing_and_cost_management/apis/notifications.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notifications.create_notification

- **Route**: `POST /#CreateNotification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def create_notification(x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateNotificationErrorBody]`
- **Error**: `CreateNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 405, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_notifications_api.py` |
| `CreateNotificationErrorBody` | `amazon_billing_and_cost_management/errors/create_notification_error.py` |

### client.notifications.delete_notification

- **Route**: `POST /#DeleteNotification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def delete_notification(x_amz_target: XAmzTargetDeleteNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteNotificationErrorBody]`
- **Error**: `DeleteNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteNotificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_notification.py` |
| `DeleteNotificationErrorBody` | `amazon_billing_and_cost_management/errors/delete_notification_error.py` |

### client.notifications.describe_notifications_for_budget

- **Route**: `POST /#DescribeNotificationsForBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_notifications_for_budget(x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeNotificationsForBudgetErrorBody]`
- **Error**: `DescribeNotificationsForBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeNotificationsForBudgetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_notifications_for_budget.py` |
| `DescribeNotificationsForBudgetErrorBody` | `amazon_billing_and_cost_management/errors/describe_notifications_for_budget_error.py` |

### client.notifications.update_notification

- **Route**: `POST /#UpdateNotification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def update_notification(x_amz_target: XAmzTargetUpdateNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateNotificationErrorBody]`
- **Error**: `UpdateNotificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateNotificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_notification.py` |
| `UpdateNotificationErrorBody` | `amazon_billing_and_cost_management/errors/update_notification_error.py` |

