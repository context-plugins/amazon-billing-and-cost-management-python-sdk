<!-- Generated file — do not edit; regenerated with the SDK. -->

# CostCategoryDefinition — operations

Accessor: `client.cost_category_definition` · Source: `amazon_billing_and_cost_management/apis/cost_category_definition.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cost_category_definition.create_cost_category_definition2

- **Route**: `POST /#CreateCostCategoryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_cost_category_definition2(x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCostCategoryDefinition2ErrorBody]`
- **Error**: `CreateCostCategoryDefinition2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCostCategoryDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_create_cost_category_definition.py` |
| `CreateCostCategoryDefinition2ErrorBody` | `amazon_billing_and_cost_management/errors/create_cost_category_definition2_error.py` |

### client.cost_category_definition.delete_cost_category_definition

- **Route**: `POST /#DeleteCostCategoryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_cost_category_definition(x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCostCategoryDefinitionErrorBody]`
- **Error**: `DeleteCostCategoryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCostCategoryDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_cost_category_definition.py` |
| `DeleteCostCategoryDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/delete_cost_category_definition_error.py` |

### client.cost_category_definition.describe_cost_category_definition

- **Route**: `POST /#DescribeCostCategoryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_cost_category_definition(x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCostCategoryDefinitionErrorBody]`
- **Error**: `DescribeCostCategoryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeCostCategoryDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_cost_category_definition.py` |
| `DescribeCostCategoryDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/describe_cost_category_definition_error.py` |

### client.cost_category_definition.list_cost_category_definitions2

- **Route**: `POST /#ListCostCategoryDefinitions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cost_category_definitions2(x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCostCategoryDefinitions2ErrorBody]`
- **Error**: `ListCostCategoryDefinitions2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCostCategoryDefinitionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_definitions.py` |
| `ListCostCategoryDefinitions2ErrorBody` | `amazon_billing_and_cost_management/errors/list_cost_category_definitions2_error.py` |

### client.cost_category_definition.update_cost_category_definition

- **Route**: `POST /#UpdateCostCategoryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_cost_category_definition(x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCostCategoryDefinitionErrorBody]`
- **Error**: `UpdateCostCategoryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCostCategoryDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_cost_category_definition.py` |
| `UpdateCostCategoryDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/update_cost_category_definition_error.py` |

