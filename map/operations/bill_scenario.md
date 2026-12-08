<!-- Generated file — do not edit; regenerated with the SDK. -->

# BillScenario — operations

Accessor: `client.bill_scenario` · Source: `amazon_billing_and_cost_management/apis/bill_scenario.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.bill_scenario.create_bill_scenario

- **Route**: `POST /#CreateBillScenario`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def create_bill_scenario(x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBillScenarioErrorBody]`
- **Error**: `CreateBillScenarioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_bill_scenario_api.py` |
| `CreateBillScenarioErrorBody` | `amazon_billing_and_cost_management/errors/create_bill_scenario_error.py` |

### client.bill_scenario.delete_bill_scenario

- **Route**: `POST /#DeleteBillScenario`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def delete_bill_scenario(x_amz_target: XAmzTargetDeleteBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBillScenarioErrorBody]`
- **Error**: `DeleteBillScenarioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBillScenarioOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_bill_scenario.py` |
| `DeleteBillScenarioErrorBody` | `amazon_billing_and_cost_management/errors/delete_bill_scenario_error.py` |

### client.bill_scenario.get_bill_scenario

- **Route**: `POST /#GetBillScenario`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def get_bill_scenario(x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBillScenarioErrorBody]`
- **Error**: `GetBillScenarioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBillScenarioOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_bill_scenario.py` |
| `GetBillScenarioErrorBody` | `amazon_billing_and_cost_management/errors/get_bill_scenario_error.py` |

### client.bill_scenario.list_bill_scenarios

- **Route**: `POST /#ListBillScenarios`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_scenarios(x_amz_target: XAmzTargetListBillScenariosOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillScenariosErrorBody]`
- **Error**: `ListBillScenariosErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillScenariosOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_scenarios.py` |
| `ListBillScenariosErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_scenarios_error.py` |

### client.bill_scenario.update_bill_scenario

- **Route**: `POST /#UpdateBillScenario`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def update_bill_scenario(x_amz_target: XAmzTargetUpdateBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBillScenarioErrorBody]`
- **Error**: `UpdateBillScenarioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBillScenarioOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_bill_scenario.py` |
| `UpdateBillScenarioErrorBody` | `amazon_billing_and_cost_management/errors/update_bill_scenario_error.py` |

