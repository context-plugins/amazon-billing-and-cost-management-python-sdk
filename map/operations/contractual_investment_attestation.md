<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContractualInvestmentAttestation — operations

Accessor: `client.contractual_investment_attestation` · Source: `amazon_billing_and_cost_management/apis/contractual_investment_attestation.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contractual_investment_attestation.cancel_contractual_investment_attestation

- **Route**: `POST /#CancelContractualInvestmentAttestation`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def cancel_contractual_investment_attestation(x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelContractualInvestmentAttestationErrorBody]`
- **Error**: `CancelContractualInvestmentAttestationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_contractual_investment_attestation_api.py` |
| `CancelContractualInvestmentAttestationErrorBody` | `amazon_billing_and_cost_management/errors/cancel_contractual_investment_attestation_error.py` |

### client.contractual_investment_attestation.create_contractual_investment_attestation

- **Route**: `POST /#CreateContractualInvestmentAttestation`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def create_contractual_investment_attestation(x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContractualInvestmentAttestationErrorBody]`
- **Error**: `CreateContractualInvestmentAttestationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateContractualInvestmentAttestationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_create_contractual_investment_attestation.py` |
| `CreateContractualInvestmentAttestationErrorBody` | `amazon_billing_and_cost_management/errors/create_contractual_investment_attestation_error.py` |

### client.contractual_investment_attestation.list_contractual_investment_attestations

- **Route**: `POST /#ListContractualInvestmentAttestations`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_contractual_investment_attestations(x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContractualInvestmentAttestationsErrorBody]`
- **Error**: `ListContractualInvestmentAttestationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContractualInvestmentAttestationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investment_attestations.py` |
| `ListContractualInvestmentAttestationsErrorBody` | `amazon_billing_and_cost_management/errors/list_contractual_investment_attestations_error.py` |

