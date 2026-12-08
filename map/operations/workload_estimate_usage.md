<!-- Generated file — do not edit; regenerated with the SDK. -->

# WorkloadEstimateUsage — operations

Accessor: `client.workload_estimate_usage` · Source: `amazon_billing_and_cost_management/apis/workload_estimate_usage.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workload_estimate_usage.batch_create_workload_estimate_usage

- **Route**: `POST /#BatchCreateWorkloadEstimateUsage`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_create_workload_estimate_usage(x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCreateWorkloadEstimateUsageErrorBody]`
- **Error**: `BatchCreateWorkloadEstimateUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_workload_estimate_usage_api.py` |
| `BatchCreateWorkloadEstimateUsageErrorBody` | `amazon_billing_and_cost_management/errors/batch_create_workload_estimate_usage_error.py` |

### client.workload_estimate_usage.batch_delete_workload_estimate_usage

- **Route**: `POST /#BatchDeleteWorkloadEstimateUsage`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_delete_workload_estimate_usage(x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteWorkloadEstimateUsageErrorBody]`
- **Error**: `BatchDeleteWorkloadEstimateUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_workload_estimate_usage.py` |
| `BatchDeleteWorkloadEstimateUsageErrorBody` | `amazon_billing_and_cost_management/errors/batch_delete_workload_estimate_usage_error.py` |

### client.workload_estimate_usage.batch_update_workload_estimate_usage

- **Route**: `POST /#BatchUpdateWorkloadEstimateUsage`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_update_workload_estimate_usage(x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchUpdateWorkloadEstimateUsageErrorBody]`
- **Error**: `BatchUpdateWorkloadEstimateUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_workload_estimate_usage.py` |
| `BatchUpdateWorkloadEstimateUsageErrorBody` | `amazon_billing_and_cost_management/errors/batch_update_workload_estimate_usage_error.py` |

### client.workload_estimate_usage.list_workload_estimate_usage

- **Route**: `POST /#ListWorkloadEstimateUsage`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_workload_estimate_usage(x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWorkloadEstimateUsageErrorBody]`
- **Error**: `ListWorkloadEstimateUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWorkloadEstimateUsageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_workload_estimate_usage.py` |
| `ListWorkloadEstimateUsageErrorBody` | `amazon_billing_and_cost_management/errors/list_workload_estimate_usage_error.py` |

