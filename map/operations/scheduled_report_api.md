<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScheduledReportApi — operations

Accessor: `client.scheduled_report_api` · Source: `amazon_billing_and_cost_management/apis/scheduled_report_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scheduled_report_api.create_scheduled_report

- **Route**: `POST /#CreateScheduledReport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def create_scheduled_report(x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateScheduledReportErrorBody]`
- **Error**: `CreateScheduledReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_scheduled_report_api.py` |
| `CreateScheduledReportErrorBody` | `amazon_billing_and_cost_management/errors/create_scheduled_report_error.py` |

### client.scheduled_report_api.delete_scheduled_report

- **Route**: `POST /#DeleteScheduledReport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def delete_scheduled_report(x_amz_target: XAmzTargetDeleteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteScheduledReportErrorBody]`
- **Error**: `DeleteScheduledReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteScheduledReportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_scheduled_report.py` |
| `DeleteScheduledReportErrorBody` | `amazon_billing_and_cost_management/errors/delete_scheduled_report_error.py` |

### client.scheduled_report_api.execute_scheduled_report

- **Route**: `POST /#ExecuteScheduledReport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def execute_scheduled_report(x_amz_target: XAmzTargetExecuteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteScheduledReportErrorBody]`
- **Error**: `ExecuteScheduledReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteScheduledReportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_execute_scheduled_report.py` |
| `ExecuteScheduledReportErrorBody` | `amazon_billing_and_cost_management/errors/execute_scheduled_report_error.py` |

### client.scheduled_report_api.get_scheduled_report

- **Route**: `POST /#GetScheduledReport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def get_scheduled_report(x_amz_target: XAmzTargetGetScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetScheduledReportErrorBody]`
- **Error**: `GetScheduledReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetScheduledReportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_scheduled_report.py` |
| `GetScheduledReportErrorBody` | `amazon_billing_and_cost_management/errors/get_scheduled_report_error.py` |

### client.scheduled_report_api.list_scheduled_reports

- **Route**: `POST /#ListScheduledReports`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def list_scheduled_reports(x_amz_target: XAmzTargetListScheduledReportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListScheduledReportsErrorBody]`
- **Error**: `ListScheduledReportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListScheduledReportsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_scheduled_reports.py` |
| `ListScheduledReportsErrorBody` | `amazon_billing_and_cost_management/errors/list_scheduled_reports_error.py` |

### client.scheduled_report_api.update_scheduled_report

- **Route**: `POST /#UpdateScheduledReport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_dashboard_api`
- **Signature**: `def update_scheduled_report(x_amz_target: XAmzTargetUpdateScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateScheduledReportErrorBody]`
- **Error**: `UpdateScheduledReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateScheduledReportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_scheduled_report.py` |
| `UpdateScheduledReportErrorBody` | `amazon_billing_and_cost_management/errors/update_scheduled_report_error.py` |

