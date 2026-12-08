<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillScenarioCommitmentModification — operations

Accessor: `client.bill_scenario_commitment_modification` · Source: `amazon_billing_and_cost_management/apis/bill_scenario_commitment_modification.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bill_scenario_commitment_modification.batch_create_bill_scenario_commitment_modification

- **Route**: `POST /#BatchCreateBillScenarioCommitmentModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_create_bill_scenario_commitment_modification(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCreateBillScenarioCommitmentModificationErrorBody]`
- **Error**: `BatchCreateBillScenarioCommitmentModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_commitment_modification_api.py` |
| `BatchCreateBillScenarioCommitmentModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_create_bill_scenario_commitment_modification_error.py` |

### client.bill_scenario_commitment_modification.batch_delete_bill_scenario_commitment_modification

- **Route**: `POST /#BatchDeleteBillScenarioCommitmentModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_delete_bill_scenario_commitment_modification(x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteBillScenarioCommitmentModificationErrorBody]`
- **Error**: `BatchDeleteBillScenarioCommitmentModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_delete_bill_scenario_commitment_modification.py` |
| `BatchDeleteBillScenarioCommitmentModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_delete_bill_scenario_commitment_modification_error.py` |

### client.bill_scenario_commitment_modification.batch_update_bill_scenario_commitment_modification

- **Route**: `POST /#BatchUpdateBillScenarioCommitmentModification`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def batch_update_bill_scenario_commitment_modification(x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchUpdateBillScenarioCommitmentModificationErrorBody]`
- **Error**: `BatchUpdateBillScenarioCommitmentModificationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_update_bill_scenario_commitment_modification.py` |
| `BatchUpdateBillScenarioCommitmentModificationErrorBody` | `amazon_billing_and_cost_management/errors/batch_update_bill_scenario_commitment_modification_error.py` |

### client.bill_scenario_commitment_modification.list_bill_scenario_commitment_modifications

- **Route**: `POST /#ListBillScenarioCommitmentModifications`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_scenario_commitment_modifications(x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillScenarioCommitmentModificationsErrorBody]`
- **Error**: `ListBillScenarioCommitmentModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillScenarioCommitmentModificationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenario_commitment_modifications.py` |
| `ListBillScenarioCommitmentModificationsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_scenario_commitment_modifications_error.py` |

