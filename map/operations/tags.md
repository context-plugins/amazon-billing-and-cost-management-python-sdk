<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_billing_and_cost_management/apis/tags.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.get_tags

- **Route**: `POST /#GetTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_tags(x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTagsErrorBody]`
- **Error**: `GetTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceTagsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_tags_api.py` |
| `GetTagsErrorBody` | `amazon_billing_and_cost_management/errors/get_tags_error.py` |

### client.tags.list_cost_allocation_tags

- **Route**: `POST /#ListCostAllocationTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cost_allocation_tags(x_amz_target: XAmzTargetListCostAllocationTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCostAllocationTagsErrorBody]`
- **Error**: `ListCostAllocationTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCostAllocationTagsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_allocation_tags.py` |
| `ListCostAllocationTagsErrorBody` | `amazon_billing_and_cost_management/errors/list_cost_allocation_tags_error.py` |

### client.tags.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_billing_and_cost_management/errors/list_tags_for_resource_error.py` |

### client.tags.list_tags_for_resource_aws_cost_explorer_service_tags_api

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_tags_for_resource_aws_cost_explorer_service_tags_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `BillingconductorListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[BillingconductorListTagsForResourceResponse, ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody]`
- **Error**: `ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BillingconductorListTagsForResourceResponse` | `amazon_billing_and_cost_management/models/billingconductor_list_tags_for_resource_response.py` |
| `ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody` | `amazon_billing_and_cost_management/errors/list_tags_for_resource_aws_cost_explorer_service_tags_api_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.tags.tag_resource2

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def tag_resource2(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResource2ErrorBody]`
- **Error**: `TagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_billing_and_cost_management/models/tags_request.py` |
| `TagsRequestDict` | `amazon_billing_and_cost_management/models/tags_request.py` |
| `TagResource2ErrorBody` | `amazon_billing_and_cost_management/errors/tag_resource2_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.tags.untag_resource2

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def untag_resource2(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource2ErrorBody` | `amazon_billing_and_cost_management/errors/untag_resource2_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

