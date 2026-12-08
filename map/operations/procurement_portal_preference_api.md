<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProcurementPortalPreferenceApi — operations

Accessor: `client.procurement_portal_preference_api` · Source: `amazon_billing_and_cost_management/apis/procurement_portal_preference_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.procurement_portal_preference_api.create_procurement_portal_preference

- **Route**: `POST /#CreateProcurementPortalPreference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def create_procurement_portal_preference(x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProcurementPortalPreferenceErrorBody]`
- **Error**: `CreateProcurementPortalPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_procurement_portal_preference_api.py` |
| `CreateProcurementPortalPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/create_procurement_portal_preference_error.py` |

### client.procurement_portal_preference_api.delete_procurement_portal_preference

- **Route**: `POST /#DeleteProcurementPortalPreference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def delete_procurement_portal_preference(x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProcurementPortalPreferenceErrorBody]`
- **Error**: `DeleteProcurementPortalPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProcurementPortalPreferenceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_procurement_portal_preference.py` |
| `DeleteProcurementPortalPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/delete_procurement_portal_preference_error.py` |

### client.procurement_portal_preference_api.get_procurement_portal_preference

- **Route**: `POST /#GetProcurementPortalPreference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def get_procurement_portal_preference(x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProcurementPortalPreferenceErrorBody]`
- **Error**: `GetProcurementPortalPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProcurementPortalPreferenceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_procurement_portal_preference.py` |
| `GetProcurementPortalPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/get_procurement_portal_preference_error.py` |

### client.procurement_portal_preference_api.list_procurement_portal_preferences

- **Route**: `POST /#ListProcurementPortalPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def list_procurement_portal_preferences(x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProcurementPortalPreferencesErrorBody]`
- **Error**: `ListProcurementPortalPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProcurementPortalPreferencesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portal_preferences.py` |
| `ListProcurementPortalPreferencesErrorBody` | `amazon_billing_and_cost_management/errors/list_procurement_portal_preferences_error.py` |

### client.procurement_portal_preference_api.put_procurement_portal_preference

- **Route**: `POST /#PutProcurementPortalPreference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def put_procurement_portal_preference(x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutProcurementPortalPreferenceErrorBody]`
- **Error**: `PutProcurementPortalPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutProcurementPortalPreferenceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_put_procurement_portal_preference.py` |
| `PutProcurementPortalPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/put_procurement_portal_preference_error.py` |

