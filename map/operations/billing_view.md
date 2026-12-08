<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillingView — operations

Accessor: `client.billing_view` · Source: `amazon_billing_and_cost_management/apis/billing_view.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.billing_view.create_billing_view

- **Route**: `POST /#CreateBillingView`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def create_billing_view(x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBillingViewErrorBody]`
- **Error**: `CreateBillingViewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_billing_view_api.py` |
| `CreateBillingViewErrorBody` | `amazon_billing_and_cost_management/errors/create_billing_view_error.py` |

### client.billing_view.delete_billing_view

- **Route**: `POST /#DeleteBillingView`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def delete_billing_view(x_amz_target: XAmzTargetDeleteBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBillingViewErrorBody]`
- **Error**: `DeleteBillingViewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBillingViewOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_billing_view.py` |
| `DeleteBillingViewErrorBody` | `amazon_billing_and_cost_management/errors/delete_billing_view_error.py` |

### client.billing_view.get_billing_view

- **Route**: `POST /#GetBillingView`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_billing_view(x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBillingViewErrorBody]`
- **Error**: `GetBillingViewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBillingViewOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_billing_view.py` |
| `GetBillingViewErrorBody` | `amazon_billing_and_cost_management/errors/get_billing_view_error.py` |

### client.billing_view.list_billing_views

- **Route**: `POST /#ListBillingViews`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_billing_views(x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillingViewsErrorBody]`
- **Error**: `ListBillingViewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillingViewsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_billing_views.py` |
| `ListBillingViewsErrorBody` | `amazon_billing_and_cost_management/errors/list_billing_views_error.py` |

### client.billing_view.update_billing_view

- **Route**: `POST /#UpdateBillingView`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def update_billing_view(x_amz_target: XAmzTargetUpdateBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBillingViewErrorBody]`
- **Error**: `UpdateBillingViewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBillingViewOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_billing_view.py` |
| `UpdateBillingViewErrorBody` | `amazon_billing_and_cost_management/errors/update_billing_view_error.py` |

