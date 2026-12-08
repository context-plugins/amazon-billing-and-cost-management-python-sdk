<!-- Generated file — do not edit; regenerated with the SDK. -->

# Recommendations — operations

Accessor: `client.recommendations` · Source: `amazon_billing_and_cost_management/apis/recommendations.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recommendations.get_recommendation

- **Route**: `POST /#GetRecommendation`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def get_recommendation(x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRecommendationErrorBody]`
- **Error**: `GetRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_recommendations_api.py` |
| `GetRecommendationErrorBody` | `amazon_billing_and_cost_management/errors/get_recommendation_error.py` |

### client.recommendations.get_reservation_purchase_recommendation

- **Route**: `POST /#GetReservationPurchaseRecommendation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_reservation_purchase_recommendation(x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetReservationPurchaseRecommendationErrorBody]`
- **Error**: `GetReservationPurchaseRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetReservationPurchaseRecommendationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_purchase_recommendation.py` |
| `GetReservationPurchaseRecommendationErrorBody` | `amazon_billing_and_cost_management/errors/get_reservation_purchase_recommendation_error.py` |

### client.recommendations.get_rightsizing_recommendation

- **Route**: `POST /#GetRightsizingRecommendation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_rightsizing_recommendation(x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRightsizingRecommendationErrorBody]`
- **Error**: `GetRightsizingRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRightsizingRecommendationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_rightsizing_recommendation.py` |
| `GetRightsizingRecommendationErrorBody` | `amazon_billing_and_cost_management/errors/get_rightsizing_recommendation_error.py` |

### client.recommendations.get_savings_plans_purchase_recommendation

- **Route**: `POST /#GetSavingsPlansPurchaseRecommendation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_savings_plans_purchase_recommendation(x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSavingsPlansPurchaseRecommendationErrorBody]`
- **Error**: `GetSavingsPlansPurchaseRecommendationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_purchase_recommendation.py` |
| `GetSavingsPlansPurchaseRecommendationErrorBody` | `amazon_billing_and_cost_management/errors/get_savings_plans_purchase_recommendation_error.py` |

### client.recommendations.list_recommendations

- **Route**: `POST /#ListRecommendations`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def list_recommendations(x_amz_target: XAmzTargetListRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRecommendationsErrorBody]`
- **Error**: `ListRecommendationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRecommendationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommendations.py` |
| `ListRecommendationsErrorBody` | `amazon_billing_and_cost_management/errors/list_recommendations_error.py` |

