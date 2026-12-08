<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillEstimate — operations

Accessor: `client.bill_estimate` · Source: `amazon_billing_and_cost_management/apis/bill_estimate.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bill_estimate.create_bill_estimate

- **Route**: `POST /#CreateBillEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def create_bill_estimate(x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBillEstimateErrorBody]`
- **Error**: `CreateBillEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_estimate_api.py` |
| `CreateBillEstimateErrorBody` | `amazon_billing_and_cost_management/errors/create_bill_estimate_error.py` |

### client.bill_estimate.delete_bill_estimate

- **Route**: `POST /#DeleteBillEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def delete_bill_estimate(x_amz_target: XAmzTargetDeleteBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBillEstimateErrorBody]`
- **Error**: `DeleteBillEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBillEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_bill_estimate.py` |
| `DeleteBillEstimateErrorBody` | `amazon_billing_and_cost_management/errors/delete_bill_estimate_error.py` |

### client.bill_estimate.get_bill_estimate

- **Route**: `POST /#GetBillEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def get_bill_estimate(x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBillEstimateErrorBody]`
- **Error**: `GetBillEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBillEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_bill_estimate.py` |
| `GetBillEstimateErrorBody` | `amazon_billing_and_cost_management/errors/get_bill_estimate_error.py` |

### client.bill_estimate.list_bill_estimates

- **Route**: `POST /#ListBillEstimates`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_estimates(x_amz_target: XAmzTargetListBillEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillEstimatesErrorBody]`
- **Error**: `ListBillEstimatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillEstimatesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimates.py` |
| `ListBillEstimatesErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_estimates_error.py` |

### client.bill_estimate.update_bill_estimate

- **Route**: `POST /#UpdateBillEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def update_bill_estimate(x_amz_target: XAmzTargetUpdateBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBillEstimateErrorBody]`
- **Error**: `UpdateBillEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBillEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_bill_estimate.py` |
| `UpdateBillEstimateErrorBody` | `amazon_billing_and_cost_management/errors/update_bill_estimate_error.py` |

