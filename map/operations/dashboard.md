<!-- Generated file — do not edit; regenerated with the SDK. -->

# Dashboard — operations

Accessor: `client.dashboard` · Source: `amazon_billing_and_cost_management/apis/dashboard.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dashboard.create_dashboard

- **Route**: `POST /#CreateDashboard`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def create_dashboard(x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDashboardErrorBody]`
- **Error**: `CreateDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceDashboardApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_dashboard_api.py` |
| `CreateDashboardErrorBody` | `amazon_billing_and_cost_management/errors/create_dashboard_error.py` |

### client.dashboard.delete_dashboard

- **Route**: `POST /#DeleteDashboard`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def delete_dashboard(x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDashboardErrorBody]`
- **Error**: `DeleteDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDashboardOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_dashboard.py` |
| `DeleteDashboardErrorBody` | `amazon_billing_and_cost_management/errors/delete_dashboard_error.py` |

### client.dashboard.get_dashboard

- **Route**: `POST /#GetDashboard`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def get_dashboard(x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDashboardErrorBody]`
- **Error**: `GetDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDashboardOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_dashboard.py` |
| `GetDashboardErrorBody` | `amazon_billing_and_cost_management/errors/get_dashboard_error.py` |

### client.dashboard.list_dashboards

- **Route**: `POST /#ListDashboards`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def list_dashboards(x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDashboardsErrorBody]`
- **Error**: `ListDashboardsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDashboardsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_dashboards.py` |
| `ListDashboardsErrorBody` | `amazon_billing_and_cost_management/errors/list_dashboards_error.py` |

### client.dashboard.update_dashboard

- **Route**: `POST /#UpdateDashboard`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def update_dashboard(x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDashboardErrorBody]`
- **Error**: `UpdateDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDashboardOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_dashboard.py` |
| `UpdateDashboardErrorBody` | `amazon_billing_and_cost_management/errors/update_dashboard_error.py` |

