<!-- Generated file — do not edit; regenerated with the SDK. -->

# BudgetActions — operations

Accessor: `client.budget_actions` · Source: `amazon_billing_and_cost_management/apis/budget_actions.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.budget_actions.create_budget_action

- **Route**: `POST /#CreateBudgetAction`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def create_budget_action(x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBudgetActionErrorBody]`
- **Error**: `CreateBudgetActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 405, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_budget_actions_api.py` |
| `CreateBudgetActionErrorBody` | `amazon_billing_and_cost_management/errors/create_budget_action_error.py` |

### client.budget_actions.delete_budget_action

- **Route**: `POST /#DeleteBudgetAction`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def delete_budget_action(x_amz_target: XAmzTargetDeleteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBudgetActionErrorBody]`
- **Error**: `DeleteBudgetActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBudgetActionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_budget_action.py` |
| `DeleteBudgetActionErrorBody` | `amazon_billing_and_cost_management/errors/delete_budget_action_error.py` |

### client.budget_actions.describe_budget_action

- **Route**: `POST /#DescribeBudgetAction`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_action(x_amz_target: XAmzTargetDescribeBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetActionErrorBody]`
- **Error**: `DescribeBudgetActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetActionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_action.py` |
| `DescribeBudgetActionErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_action_error.py` |

### client.budget_actions.describe_budget_actions_for_account

- **Route**: `POST /#DescribeBudgetActionsForAccount`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_actions_for_account(x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetActionsForAccountErrorBody]`
- **Error**: `DescribeBudgetActionsForAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetActionsForAccountOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_actions_for_account.py` |
| `DescribeBudgetActionsForAccountErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_actions_for_account_error.py` |

### client.budget_actions.describe_budget_actions_for_budget

- **Route**: `POST /#DescribeBudgetActionsForBudget`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_actions_for_budget(x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetActionsForBudgetErrorBody]`
- **Error**: `DescribeBudgetActionsForBudgetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetActionsForBudgetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_actions_for_budget.py` |
| `DescribeBudgetActionsForBudgetErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_actions_for_budget_error.py` |

### client.budget_actions.execute_budget_action

- **Route**: `POST /#ExecuteBudgetAction`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def execute_budget_action(x_amz_target: XAmzTargetExecuteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ExecuteBudgetActionErrorBody]`
- **Error**: `ExecuteBudgetActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetExecuteBudgetActionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_execute_budget_action.py` |
| `ExecuteBudgetActionErrorBody` | `amazon_billing_and_cost_management/errors/execute_budget_action_error.py` |

### client.budget_actions.update_budget_action

- **Route**: `POST /#UpdateBudgetAction`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def update_budget_action(x_amz_target: XAmzTargetUpdateBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBudgetActionErrorBody]`
- **Error**: `UpdateBudgetActionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBudgetActionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_budget_action.py` |
| `UpdateBudgetActionErrorBody` | `amazon_billing_and_cost_management/errors/update_budget_action_error.py` |

