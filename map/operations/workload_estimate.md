<!-- Generated file — do not edit; regenerated with the SDK. -->

# WorkloadEstimate — operations

Accessor: `client.workload_estimate` · Source: `amazon_billing_and_cost_management/apis/workload_estimate.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workload_estimate.create_workload_estimate

- **Route**: `POST /#CreateWorkloadEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def create_workload_estimate(x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateWorkloadEstimateErrorBody]`
- **Error**: `CreateWorkloadEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_workload_estimate_api.py` |
| `CreateWorkloadEstimateErrorBody` | `amazon_billing_and_cost_management/errors/create_workload_estimate_error.py` |

### client.workload_estimate.delete_workload_estimate

- **Route**: `POST /#DeleteWorkloadEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def delete_workload_estimate(x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWorkloadEstimateErrorBody]`
- **Error**: `DeleteWorkloadEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteWorkloadEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_workload_estimate.py` |
| `DeleteWorkloadEstimateErrorBody` | `amazon_billing_and_cost_management/errors/delete_workload_estimate_error.py` |

### client.workload_estimate.get_workload_estimate

- **Route**: `POST /#GetWorkloadEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def get_workload_estimate(x_amz_target: XAmzTargetGetWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetWorkloadEstimateErrorBody]`
- **Error**: `GetWorkloadEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetWorkloadEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_workload_estimate.py` |
| `GetWorkloadEstimateErrorBody` | `amazon_billing_and_cost_management/errors/get_workload_estimate_error.py` |

### client.workload_estimate.list_workload_estimates

- **Route**: `POST /#ListWorkloadEstimates`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_workload_estimates(x_amz_target: XAmzTargetListWorkloadEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWorkloadEstimatesErrorBody]`
- **Error**: `ListWorkloadEstimatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWorkloadEstimatesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_workload_estimates.py` |
| `ListWorkloadEstimatesErrorBody` | `amazon_billing_and_cost_management/errors/list_workload_estimates_error.py` |

### client.workload_estimate.update_workload_estimate

- **Route**: `POST /#UpdateWorkloadEstimate`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def update_workload_estimate(x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateWorkloadEstimateErrorBody]`
- **Error**: `UpdateWorkloadEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateWorkloadEstimateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_workload_estimate.py` |
| `UpdateWorkloadEstimateErrorBody` | `amazon_billing_and_cost_management/errors/update_workload_estimate_error.py` |

