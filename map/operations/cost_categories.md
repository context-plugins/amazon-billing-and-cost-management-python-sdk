<!-- Generated file — do not edit; regenerated with the SDK. -->

# CostCategories — operations

Accessor: `client.cost_categories` · Source: `amazon_billing_and_cost_management/apis/cost_categories.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cost_categories.create_cost_category_definition

- **Route**: `POST /#CreateCostCategoryDefinition`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_cost_category_definition(x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCostCategoryDefinitionErrorBody]`
- **Error**: `CreateCostCategoryDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCostCategoryDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_create_cost_category_definition.py` |
| `CreateCostCategoryDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/create_cost_category_definition_error.py` |

### client.cost_categories.get_cost_categories

- **Route**: `POST /#GetCostCategories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_categories(x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostCategoriesErrorBody]`
- **Error**: `GetCostCategoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_cost_categories_api.py` |
| `GetCostCategoriesErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_categories_error.py` |

### client.cost_categories.list_cost_category_definitions

- **Route**: `POST /#ListCostCategoryDefinitions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cost_category_definitions(x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCostCategoryDefinitionsErrorBody]`
- **Error**: `ListCostCategoryDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCostCategoryDefinitionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_definitions.py` |
| `ListCostCategoryDefinitionsErrorBody` | `amazon_billing_and_cost_management/errors/list_cost_category_definitions_error.py` |

