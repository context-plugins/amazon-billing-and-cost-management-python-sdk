<!-- Generated file — do not edit; regenerated with the SDK. -->

# CostAndUsage — operations

Accessor: `client.cost_and_usage` · Source: `amazon_billing_and_cost_management/apis/cost_and_usage.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cost_and_usage.get_cost_and_usage

- **Route**: `POST /#GetCostAndUsage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_and_usage(x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostAndUsageErrorBody]`
- **Error**: `GetCostAndUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_cost_and_usage_api.py` |
| `GetCostAndUsageErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_and_usage_error.py` |

### client.cost_and_usage.get_cost_and_usage_with_resources

- **Route**: `POST /#GetCostAndUsageWithResources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_and_usage_with_resources(x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostAndUsageWithResourcesErrorBody]`
- **Error**: `GetCostAndUsageWithResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCostAndUsageWithResourcesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_and_usage_with_resources.py` |
| `GetCostAndUsageWithResourcesErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_and_usage_with_resources_error.py` |

### client.cost_and_usage.get_dimension_values

- **Route**: `POST /#GetDimensionValues`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_dimension_values(x_amz_target: XAmzTargetGetDimensionValuesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDimensionValuesErrorBody]`
- **Error**: `GetDimensionValuesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDimensionValuesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_dimension_values.py` |
| `GetDimensionValuesErrorBody` | `amazon_billing_and_cost_management/errors/get_dimension_values_error.py` |

