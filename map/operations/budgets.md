<!-- Generated file — do not edit; regenerated with the SDK. -->

# Budgets — operations

Accessor: `client.budgets` · Source: `amazon_billing_and_cost_management/apis/budgets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.budgets.create_budget

- **Route**: `POST /#CreateBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def create_budget(x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBudgetErrorBody]`
- **Error**: `CreateBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 405, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_budgets_api.py` |
| `CreateBudgetErrorBody` | `amazon_billing_and_cost_management/errors/create_budget_error.py` |

### client.budgets.delete_budget

- **Route**: `POST /#DeleteBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def delete_budget(x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBudgetErrorBody]`
- **Error**: `DeleteBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBudgetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_budget.py` |
| `DeleteBudgetErrorBody` | `amazon_billing_and_cost_management/errors/delete_budget_error.py` |

### client.budgets.describe_budget

- **Route**: `POST /#DescribeBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget(x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetErrorBody]`
- **Error**: `DescribeBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget.py` |
| `DescribeBudgetErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_error.py` |

### client.budgets.describe_budgets

- **Route**: `POST /#DescribeBudgets`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budgets(x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetsErrorBody]`
- **Error**: `DescribeBudgetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budgets.py` |
| `DescribeBudgetsErrorBody` | `amazon_billing_and_cost_management/errors/describe_budgets_error.py` |

### client.budgets.update_budget

- **Route**: `POST /#UpdateBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def update_budget(x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBudgetErrorBody]`
- **Error**: `UpdateBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBudgetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_budget.py` |
| `UpdateBudgetErrorBody` | `amazon_billing_and_cost_management/errors/update_budget_error.py` |

