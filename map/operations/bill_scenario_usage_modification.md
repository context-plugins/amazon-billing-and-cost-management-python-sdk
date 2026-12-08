<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillScenarioUsageModification — operations

Accessor: `client.bill_scenario_usage_modification` · Source: `amazon_billing_and_cost_management/apis/bill_scenario_usage_modification.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bill_scenario_usage_modification.batch_create_bill_scenario_usage_modification

- **Route**: `POST /#BatchCreateBillScenarioUsageModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_create_bill_scenario_usage_modification(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCreateBillScenarioUsageModificationErrorBody]`
- **Error**: `BatchCreateBillScenarioUsageModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_usage_modification_api.py` |
| `BatchCreateBillScenarioUsageModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_create_bill_scenario_usage_modification_error.py` |

### client.bill_scenario_usage_modification.batch_delete_bill_scenario_usage_modification

- **Route**: `POST /#BatchDeleteBillScenarioUsageModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_delete_bill_scenario_usage_modification(x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteBillScenarioUsageModificationErrorBody]`
- **Error**: `BatchDeleteBillScenarioUsageModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_bill_scenario_usage_modification.py` |
| `BatchDeleteBillScenarioUsageModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_usage_modification_error.py` |

### client.bill_scenario_usage_modification.batch_update_bill_scenario_usage_modification

- **Route**: `POST /#BatchUpdateBillScenarioUsageModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_update_bill_scenario_usage_modification(x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchUpdateBillScenarioUsageModificationErrorBody]`
- **Error**: `BatchUpdateBillScenarioUsageModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_bill_scenario_usage_modification.py` |
| `BatchUpdateBillScenarioUsageModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_update_bill_scenario_usage_modification_error.py` |

### client.bill_scenario_usage_modification.list_bill_scenario_usage_modifications

- **Route**: `POST /#ListBillScenarioUsageModifications`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_scenario_usage_modifications(x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillScenarioUsageModificationsErrorBody]`
- **Error**: `ListBillScenarioUsageModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillScenarioUsageModificationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenario_usage_modifications.py` |
| `ListBillScenarioUsageModificationsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_scenario_usage_modifications_error.py` |

