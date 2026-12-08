<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contract — operations

Accessor: `client.contract` · Source: `amazon_billing_and_cost_management/apis/contract.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contract.associate_contract

- **Route**: `POST /#AssociateContract`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def associate_contract(x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateContractErrorBody]`
- **Error**: `AssociateContractErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceContractApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_contract_api.py` |
| `AssociateContractErrorBody` | `amazon_billing_and_cost_management/errors/associate_contract_error.py` |

### client.contract.disassociate_contract

- **Route**: `POST /#DisassociateContract`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def disassociate_contract(x_amz_target: XAmzTargetDisassociateContractOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateContractErrorBody]`
- **Error**: `DisassociateContractErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateContractOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_disassociate_contract.py` |
| `DisassociateContractErrorBody` | `amazon_billing_and_cost_management/errors/disassociate_contract_error.py` |

### client.contract.list_contracts

- **Route**: `POST /#ListContracts`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_contracts(x_amz_target: XAmzTargetListContractsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContractsErrorBody]`
- **Error**: `ListContractsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContractsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_contracts.py` |
| `ListContractsErrorBody` | `amazon_billing_and_cost_management/errors/list_contracts_error.py` |

