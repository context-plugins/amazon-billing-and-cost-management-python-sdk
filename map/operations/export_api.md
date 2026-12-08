<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExportApi — operations

Accessor: `client.export_api` · Source: `amazon_billing_and_cost_management/apis/export_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.export_api.create_export

- **Route**: `POST /#CreateExport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def create_export(x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateExportErrorBody]`
- **Error**: `CreateExportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceExportApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_export_api.py` |
| `CreateExportErrorBody` | `amazon_billing_and_cost_management/errors/create_export_error.py` |

### client.export_api.delete_export

- **Route**: `POST /#DeleteExport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def delete_export(x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteExportErrorBody]`
- **Error**: `DeleteExportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteExportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_export.py` |
| `DeleteExportErrorBody` | `amazon_billing_and_cost_management/errors/delete_export_error.py` |

### client.export_api.get_export

- **Route**: `POST /#GetExport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def get_export(x_amz_target: XAmzTargetGetExportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetExportErrorBody]`
- **Error**: `GetExportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetExportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_export.py` |
| `GetExportErrorBody` | `amazon_billing_and_cost_management/errors/get_export_error.py` |

### client.export_api.list_exports

- **Route**: `POST /#ListExports`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def list_exports(x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExportsErrorBody]`
- **Error**: `ListExportsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExportsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_exports.py` |
| `ListExportsErrorBody` | `amazon_billing_and_cost_management/errors/list_exports_error.py` |

### client.export_api.update_export

- **Route**: `POST /#UpdateExport`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def update_export(x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateExportErrorBody]`
- **Error**: `UpdateExportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateExportOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_export.py` |
| `UpdateExportErrorBody` | `amazon_billing_and_cost_management/errors/update_export_error.py` |

