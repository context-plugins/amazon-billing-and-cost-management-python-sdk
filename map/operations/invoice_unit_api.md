<!-- Generated file — do not edit; regenerated with the SDK. -->

# InvoiceUnitApi — operations

Accessor: `client.invoice_unit_api` · Source: `amazon_billing_and_cost_management/apis/invoice_unit_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invoice_unit_api.create_invoice_unit

- **Route**: `POST /#CreateInvoiceUnit`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def create_invoice_unit(x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInvoiceUnitErrorBody]`
- **Error**: `CreateInvoiceUnitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_invoice_unit_api.py` |
| `CreateInvoiceUnitErrorBody` | `amazon_billing_and_cost_management/errors/create_invoice_unit_error.py` |

### client.invoice_unit_api.delete_invoice_unit

- **Route**: `POST /#DeleteInvoiceUnit`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def delete_invoice_unit(x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInvoiceUnitErrorBody]`
- **Error**: `DeleteInvoiceUnitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInvoiceUnitOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_invoice_unit.py` |
| `DeleteInvoiceUnitErrorBody` | `amazon_billing_and_cost_management/errors/delete_invoice_unit_error.py` |

### client.invoice_unit_api.get_invoice_unit

- **Route**: `POST /#GetInvoiceUnit`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def get_invoice_unit(x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInvoiceUnitErrorBody]`
- **Error**: `GetInvoiceUnitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInvoiceUnitOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_invoice_unit.py` |
| `GetInvoiceUnitErrorBody` | `amazon_billing_and_cost_management/errors/get_invoice_unit_error.py` |

### client.invoice_unit_api.list_invoice_units

- **Route**: `POST /#ListInvoiceUnits`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def list_invoice_units(x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInvoiceUnitsErrorBody]`
- **Error**: `ListInvoiceUnitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInvoiceUnitsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_invoice_units.py` |
| `ListInvoiceUnitsErrorBody` | `amazon_billing_and_cost_management/errors/list_invoice_units_error.py` |

### client.invoice_unit_api.update_invoice_unit

- **Route**: `POST /#UpdateInvoiceUnit`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def update_invoice_unit(x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInvoiceUnitErrorBody]`
- **Error**: `UpdateInvoiceUnitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInvoiceUnitOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_invoice_unit.py` |
| `UpdateInvoiceUnitErrorBody` | `amazon_billing_and_cost_management/errors/update_invoice_unit_error.py` |

