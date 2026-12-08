<!-- Generated file — do not edit; regenerated with the SDK. -->

# SourceView — operations

Accessor: `client.source_view` · Source: `amazon_billing_and_cost_management/apis/source_view.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.source_view.associate_source_views

- **Route**: `POST /#AssociateSourceViews`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def associate_source_views(x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateSourceViewsErrorBody]`
- **Error**: `AssociateSourceViewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_source_view_api.py` |
| `AssociateSourceViewsErrorBody` | `amazon_billing_and_cost_management/errors/associate_source_views_error.py` |

### client.source_view.disassociate_source_views

- **Route**: `POST /#DisassociateSourceViews`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def disassociate_source_views(x_amz_target: XAmzTargetDisassociateSourceViewsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateSourceViewsErrorBody]`
- **Error**: `DisassociateSourceViewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateSourceViewsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_disassociate_source_views.py` |
| `DisassociateSourceViewsErrorBody` | `amazon_billing_and_cost_management/errors/disassociate_source_views_error.py` |

### client.source_view.list_source_views_for_billing_view

- **Route**: `POST /#ListSourceViewsForBillingView`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_source_views_for_billing_view(x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSourceViewsForBillingViewErrorBody]`
- **Error**: `ListSourceViewsForBillingViewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSourceViewsForBillingViewOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_source_views_for_billing_view.py` |
| `ListSourceViewsForBillingViewErrorBody` | `amazon_billing_and_cost_management/errors/list_source_views_for_billing_view_error.py` |

