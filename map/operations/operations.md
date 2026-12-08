<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_billing_and_cost_management/apis/operations.py` · 130 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_accounts

- **Route**: `POST /associate-accounts`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def associate_accounts(*, body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociateAccountsOutput`
- **Returns (raw)**: `ApiResult[AssociateAccountsOutput, AssociateAccountsErrorBody]`
- **Error**: `AssociateAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociateAccountsRequest` | `amazon_billing_and_cost_management/models/associate_accounts_request.py` |
| `AssociateAccountsRequestDict` | `amazon_billing_and_cost_management/models/associate_accounts_request.py` |
| `AssociateAccountsOutput` | `amazon_billing_and_cost_management/models/associate_accounts_output.py` |
| `AssociateAccountsErrorBody` | `amazon_billing_and_cost_management/errors/associate_accounts_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.associate_pricing_rules

- **Route**: `PUT /associate-pricing-rules`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def associate_pricing_rules(*, body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociatePricingRulesOutput`
- **Returns (raw)**: `ApiResult[AssociatePricingRulesOutput, AssociatePricingRulesErrorBody]`
- **Error**: `AssociatePricingRulesErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssociatePricingRulesRequest` | `amazon_billing_and_cost_management/models/associate_pricing_rules_request.py` |
| `AssociatePricingRulesRequestDict` | `amazon_billing_and_cost_management/models/associate_pricing_rules_request.py` |
| `AssociatePricingRulesOutput` | `amazon_billing_and_cost_management/models/associate_pricing_rules_output.py` |
| `AssociatePricingRulesErrorBody` | `amazon_billing_and_cost_management/errors/associate_pricing_rules_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.batch_associate_resources_to_custom_line_item

- **Route**: `PUT /batch-associate-resources-to-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def batch_associate_resources_to_custom_line_item(*, body: BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchAssociateResourcesToCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[BatchAssociateResourcesToCustomLineItemOutput, BatchAssociateResourcesToCustomLineItemErrorBody]`
- **Error**: `BatchAssociateResourcesToCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchAssociateResourcesToCustomLineItemRequest` | `amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_request.py` |
| `BatchAssociateResourcesToCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_request.py` |
| `BatchAssociateResourcesToCustomLineItemOutput` | `amazon_billing_and_cost_management/models/batch_associate_resources_to_custom_line_item_output.py` |
| `BatchAssociateResourcesToCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/batch_associate_resources_to_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.batch_delete_tax_registration

- **Route**: `POST /BatchDeleteTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def batch_delete_tax_registration(*, body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDeleteTaxRegistrationResponse`
- **Returns (raw)**: `ApiResult[BatchDeleteTaxRegistrationResponse, BatchDeleteTaxRegistrationErrorBody]`
- **Error**: `BatchDeleteTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchDeleteTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/batch_delete_tax_registration_request.py` |
| `BatchDeleteTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/batch_delete_tax_registration_request.py` |
| `BatchDeleteTaxRegistrationResponse` | `amazon_billing_and_cost_management/models/batch_delete_tax_registration_response.py` |
| `BatchDeleteTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/batch_delete_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.batch_disassociate_resources_from_custom_line_item

- **Route**: `PUT /batch-disassociate-resources-from-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def batch_disassociate_resources_from_custom_line_item(*, body: BatchDisassociateResourcesFromCustomLineItemRequest | BatchDisassociateResourcesFromCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchDisassociateResourcesFromCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[BatchDisassociateResourcesFromCustomLineItemOutput, BatchDisassociateResourcesFromCustomLineItemErrorBody]`
- **Error**: `BatchDisassociateResourcesFromCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchDisassociateResourcesFromCustomLineItemRequest` | `amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_request.py` |
| `BatchDisassociateResourcesFromCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_request.py` |
| `BatchDisassociateResourcesFromCustomLineItemOutput` | `amazon_billing_and_cost_management/models/batch_disassociate_resources_from_custom_line_item_output.py` |
| `BatchDisassociateResourcesFromCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/batch_disassociate_resources_from_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.batch_get_invoice_profile

- **Route**: `POST /#BatchGetInvoiceProfile`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def batch_get_invoice_profile(x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetInvoiceProfileErrorBody]`
- **Error**: `BatchGetInvoiceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetInvoiceProfileOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_batch_get_invoice_profile.py` |
| `BatchGetInvoiceProfileErrorBody` | `amazon_billing_and_cost_management/errors/batch_get_invoice_profile_error.py` |

### client.operations.batch_get_tax_exemptions

- **Route**: `POST /BatchGetTaxExemptions`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def batch_get_tax_exemptions(*, body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetTaxExemptionsResponse`
- **Returns (raw)**: `ApiResult[BatchGetTaxExemptionsResponse, BatchGetTaxExemptionsErrorBody]`
- **Error**: `BatchGetTaxExemptionsErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetTaxExemptionsRequest` | `amazon_billing_and_cost_management/models/batch_get_tax_exemptions_request.py` |
| `BatchGetTaxExemptionsRequestDict` | `amazon_billing_and_cost_management/models/batch_get_tax_exemptions_request.py` |
| `BatchGetTaxExemptionsResponse` | `amazon_billing_and_cost_management/models/batch_get_tax_exemptions_response.py` |
| `BatchGetTaxExemptionsErrorBody` | `amazon_billing_and_cost_management/errors/batch_get_tax_exemptions_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.batch_put_tax_registration

- **Route**: `POST /BatchPutTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def batch_put_tax_registration(*, body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchPutTaxRegistrationResponse`
- **Returns (raw)**: `ApiResult[BatchPutTaxRegistrationResponse, BatchPutTaxRegistrationErrorBody]`
- **Error**: `BatchPutTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchPutTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/batch_put_tax_registration_request.py` |
| `BatchPutTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/batch_put_tax_registration_request.py` |
| `BatchPutTaxRegistrationResponse` | `amazon_billing_and_cost_management/models/batch_put_tax_registration_response.py` |
| `BatchPutTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/batch_put_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.create_billing_group

- **Route**: `POST /create-billing-group`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def create_billing_group(*, x_amzn_client_token: str | None = None, body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateBillingGroupOutput`
- **Returns (raw)**: `ApiResult[CreateBillingGroupOutput, CreateBillingGroupErrorBody]`
- **Error**: `CreateBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateBillingGroupRequest` | `amazon_billing_and_cost_management/models/create_billing_group_request.py` |
| `CreateBillingGroupRequestDict` | `amazon_billing_and_cost_management/models/create_billing_group_request.py` |
| `CreateBillingGroupOutput` | `amazon_billing_and_cost_management/models/create_billing_group_output.py` |
| `CreateBillingGroupErrorBody` | `amazon_billing_and_cost_management/errors/create_billing_group_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.create_custom_line_item

- **Route**: `POST /create-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def create_custom_line_item(*, x_amzn_client_token: str | None = None, body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[CreateCustomLineItemOutput, CreateCustomLineItemErrorBody]`
- **Error**: `CreateCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCustomLineItemRequest` | `amazon_billing_and_cost_management/models/create_custom_line_item_request.py` |
| `CreateCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/create_custom_line_item_request.py` |
| `CreateCustomLineItemOutput` | `amazon_billing_and_cost_management/models/create_custom_line_item_output.py` |
| `CreateCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/create_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.create_pricing_plan

- **Route**: `POST /create-pricing-plan`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def create_pricing_plan(*, x_amzn_client_token: str | None = None, body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreatePricingPlanOutput`
- **Returns (raw)**: `ApiResult[CreatePricingPlanOutput, CreatePricingPlanErrorBody]`
- **Error**: `CreatePricingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePricingPlanRequest` | `amazon_billing_and_cost_management/models/create_pricing_plan_request.py` |
| `CreatePricingPlanRequestDict` | `amazon_billing_and_cost_management/models/create_pricing_plan_request.py` |
| `CreatePricingPlanOutput` | `amazon_billing_and_cost_management/models/create_pricing_plan_output.py` |
| `CreatePricingPlanErrorBody` | `amazon_billing_and_cost_management/errors/create_pricing_plan_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.create_pricing_rule

- **Route**: `POST /create-pricing-rule`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def create_pricing_rule(*, x_amzn_client_token: str | None = None, body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreatePricingRuleOutput`
- **Returns (raw)**: `ApiResult[CreatePricingRuleOutput, CreatePricingRuleErrorBody]`
- **Error**: `CreatePricingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `ServiceLimitExceededException` [402] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreatePricingRuleRequest` | `amazon_billing_and_cost_management/models/create_pricing_rule_request.py` |
| `CreatePricingRuleRequestDict` | `amazon_billing_and_cost_management/models/create_pricing_rule_request.py` |
| `CreatePricingRuleOutput` | `amazon_billing_and_cost_management/models/create_pricing_rule_output.py` |
| `CreatePricingRuleErrorBody` | `amazon_billing_and_cost_management/errors/create_pricing_rule_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `ServiceLimitExceededException` | `amazon_billing_and_cost_management/models/service_limit_exceeded_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.create_savings_plan

- **Route**: `POST /CreateSavingsPlan`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def create_savings_plan(*, body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSavingsPlanResponse`
- **Returns (raw)**: `ApiResult[CreateSavingsPlanResponse, CreateSavingsPlanErrorBody]`
- **Error**: `CreateSavingsPlanErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansServiceQuotaExceededException` [402] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSavingsPlanRequest` | `amazon_billing_and_cost_management/models/create_savings_plan_request.py` |
| `CreateSavingsPlanRequestDict` | `amazon_billing_and_cost_management/models/create_savings_plan_request.py` |
| `CreateSavingsPlanResponse` | `amazon_billing_and_cost_management/models/create_savings_plan_response.py` |
| `CreateSavingsPlanErrorBody` | `amazon_billing_and_cost_management/errors/create_savings_plan_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansServiceQuotaExceededException` | `amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.delete_billing_group

- **Route**: `POST /delete-billing-group`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def delete_billing_group(*, body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteBillingGroupOutput`
- **Returns (raw)**: `ApiResult[DeleteBillingGroupOutput, DeleteBillingGroupErrorBody]`
- **Error**: `DeleteBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBillingGroupRequest` | `amazon_billing_and_cost_management/models/delete_billing_group_request.py` |
| `DeleteBillingGroupRequestDict` | `amazon_billing_and_cost_management/models/delete_billing_group_request.py` |
| `DeleteBillingGroupOutput` | `amazon_billing_and_cost_management/models/delete_billing_group_output.py` |
| `DeleteBillingGroupErrorBody` | `amazon_billing_and_cost_management/errors/delete_billing_group_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.delete_custom_line_item

- **Route**: `POST /delete-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def delete_custom_line_item(*, body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[DeleteCustomLineItemOutput, DeleteCustomLineItemErrorBody]`
- **Error**: `DeleteCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomLineItemRequest` | `amazon_billing_and_cost_management/models/delete_custom_line_item_request.py` |
| `DeleteCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/delete_custom_line_item_request.py` |
| `DeleteCustomLineItemOutput` | `amazon_billing_and_cost_management/models/delete_custom_line_item_output.py` |
| `DeleteCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/delete_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.delete_pricing_plan

- **Route**: `POST /delete-pricing-plan`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def delete_pricing_plan(*, body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeletePricingPlanOutput`
- **Returns (raw)**: `ApiResult[DeletePricingPlanOutput, DeletePricingPlanErrorBody]`
- **Error**: `DeletePricingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePricingPlanRequest` | `amazon_billing_and_cost_management/models/delete_pricing_plan_request.py` |
| `DeletePricingPlanRequestDict` | `amazon_billing_and_cost_management/models/delete_pricing_plan_request.py` |
| `DeletePricingPlanOutput` | `amazon_billing_and_cost_management/models/delete_pricing_plan_output.py` |
| `DeletePricingPlanErrorBody` | `amazon_billing_and_cost_management/errors/delete_pricing_plan_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.delete_pricing_rule

- **Route**: `POST /delete-pricing-rule`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def delete_pricing_rule(*, body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeletePricingRuleOutput`
- **Returns (raw)**: `ApiResult[DeletePricingRuleOutput, DeletePricingRuleErrorBody]`
- **Error**: `DeletePricingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePricingRuleRequest` | `amazon_billing_and_cost_management/models/delete_pricing_rule_request.py` |
| `DeletePricingRuleRequestDict` | `amazon_billing_and_cost_management/models/delete_pricing_rule_request.py` |
| `DeletePricingRuleOutput` | `amazon_billing_and_cost_management/models/delete_pricing_rule_output.py` |
| `DeletePricingRuleErrorBody` | `amazon_billing_and_cost_management/errors/delete_pricing_rule_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.delete_queued_savings_plan

- **Route**: `POST /DeleteQueuedSavingsPlan`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def delete_queued_savings_plan(*, body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueuedSavingsPlanErrorBody]`
- **Error**: `DeleteQueuedSavingsPlanErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansServiceQuotaExceededException` [402] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteQueuedSavingsPlanRequest` | `amazon_billing_and_cost_management/models/delete_queued_savings_plan_request.py` |
| `DeleteQueuedSavingsPlanRequestDict` | `amazon_billing_and_cost_management/models/delete_queued_savings_plan_request.py` |
| `DeleteQueuedSavingsPlanErrorBody` | `amazon_billing_and_cost_management/errors/delete_queued_savings_plan_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansServiceQuotaExceededException` | `amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.delete_supplemental_tax_registration

- **Route**: `POST /DeleteSupplementalTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def delete_supplemental_tax_registration(*, body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSupplementalTaxRegistrationErrorBody]`
- **Error**: `DeleteSupplementalTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSupplementalTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/delete_supplemental_tax_registration_request.py` |
| `DeleteSupplementalTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/delete_supplemental_tax_registration_request.py` |
| `DeleteSupplementalTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/delete_supplemental_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.delete_tax_registration

- **Route**: `POST /DeleteTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def delete_tax_registration(*, body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTaxRegistrationErrorBody]`
- **Error**: `DeleteTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/delete_tax_registration_request.py` |
| `DeleteTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/delete_tax_registration_request.py` |
| `DeleteTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/delete_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.describe_budget_action_histories

- **Route**: `POST /#DescribeBudgetActionHistories`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_action_histories(x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetActionHistoriesErrorBody]`
- **Error**: `DescribeBudgetActionHistoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetActionHistoriesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_action_histories.py` |
| `DescribeBudgetActionHistoriesErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_action_histories_error.py` |

### client.operations.describe_budget_notifications_for_account

- **Route**: `POST /#DescribeBudgetNotificationsForAccount`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_notifications_for_account(x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetNotificationsForAccountErrorBody]`
- **Error**: `DescribeBudgetNotificationsForAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetNotificationsForAccountOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_notifications_for_account.py` |
| `DescribeBudgetNotificationsForAccountErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_notifications_for_account_error.py` |

### client.operations.describe_budget_performance_history

- **Route**: `POST /#DescribeBudgetPerformanceHistory`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_budget_actions_api`
- **Signature**: `def describe_budget_performance_history(x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeBudgetPerformanceHistoryErrorBody]`
- **Error**: `DescribeBudgetPerformanceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeBudgetPerformanceHistoryOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_budget_performance_history.py` |
| `DescribeBudgetPerformanceHistoryErrorBody` | `amazon_billing_and_cost_management/errors/describe_budget_performance_history_error.py` |

### client.operations.describe_savings_plan_rates

- **Route**: `POST /DescribeSavingsPlanRates`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def describe_savings_plan_rates(*, body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSavingsPlanRatesResponse`
- **Returns (raw)**: `ApiResult[DescribeSavingsPlanRatesResponse, DescribeSavingsPlanRatesErrorBody]`
- **Error**: `DescribeSavingsPlanRatesErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSavingsPlanRatesRequest` | `amazon_billing_and_cost_management/models/describe_savings_plan_rates_request.py` |
| `DescribeSavingsPlanRatesRequestDict` | `amazon_billing_and_cost_management/models/describe_savings_plan_rates_request.py` |
| `DescribeSavingsPlanRatesResponse` | `amazon_billing_and_cost_management/models/describe_savings_plan_rates_response.py` |
| `DescribeSavingsPlanRatesErrorBody` | `amazon_billing_and_cost_management/errors/describe_savings_plan_rates_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.describe_savings_plans

- **Route**: `POST /DescribeSavingsPlans`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def describe_savings_plans(*, body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSavingsPlansResponse`
- **Returns (raw)**: `ApiResult[DescribeSavingsPlansResponse, DescribeSavingsPlansErrorBody]`
- **Error**: `DescribeSavingsPlansErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSavingsPlansRequest` | `amazon_billing_and_cost_management/models/describe_savings_plans_request.py` |
| `DescribeSavingsPlansRequestDict` | `amazon_billing_and_cost_management/models/describe_savings_plans_request.py` |
| `DescribeSavingsPlansResponse` | `amazon_billing_and_cost_management/models/describe_savings_plans_response.py` |
| `DescribeSavingsPlansErrorBody` | `amazon_billing_and_cost_management/errors/describe_savings_plans_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.describe_savings_plans_offering_rates

- **Route**: `POST /DescribeSavingsPlansOfferingRates`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def describe_savings_plans_offering_rates(*, body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSavingsPlansOfferingRatesResponse`
- **Returns (raw)**: `ApiResult[DescribeSavingsPlansOfferingRatesResponse, DescribeSavingsPlansOfferingRatesErrorBody]`
- **Error**: `DescribeSavingsPlansOfferingRatesErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSavingsPlansOfferingRatesRequest` | `amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_request.py` |
| `DescribeSavingsPlansOfferingRatesRequestDict` | `amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_request.py` |
| `DescribeSavingsPlansOfferingRatesResponse` | `amazon_billing_and_cost_management/models/describe_savings_plans_offering_rates_response.py` |
| `DescribeSavingsPlansOfferingRatesErrorBody` | `amazon_billing_and_cost_management/errors/describe_savings_plans_offering_rates_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.describe_savings_plans_offerings

- **Route**: `POST /DescribeSavingsPlansOfferings`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def describe_savings_plans_offerings(*, body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeSavingsPlansOfferingsResponse`
- **Returns (raw)**: `ApiResult[DescribeSavingsPlansOfferingsResponse, DescribeSavingsPlansOfferingsErrorBody]`
- **Error**: `DescribeSavingsPlansOfferingsErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSavingsPlansOfferingsRequest` | `amazon_billing_and_cost_management/models/describe_savings_plans_offerings_request.py` |
| `DescribeSavingsPlansOfferingsRequestDict` | `amazon_billing_and_cost_management/models/describe_savings_plans_offerings_request.py` |
| `DescribeSavingsPlansOfferingsResponse` | `amazon_billing_and_cost_management/models/describe_savings_plans_offerings_response.py` |
| `DescribeSavingsPlansOfferingsErrorBody` | `amazon_billing_and_cost_management/errors/describe_savings_plans_offerings_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.describe_services

- **Route**: `POST /#DescribeServices`
- **Auth**: `sigv4`
- **Server**: `server_api_pricing_region_amazonaws_com`
- **Signature**: `def describe_services(x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeServicesErrorBody]`
- **Error**: `DescribeServicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeServicesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_services.py` |
| `DescribeServicesErrorBody` | `amazon_billing_and_cost_management/errors/describe_services_error.py` |

### client.operations.disassociate_accounts

- **Route**: `POST /disassociate-accounts`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def disassociate_accounts(*, body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisassociateAccountsOutput`
- **Returns (raw)**: `ApiResult[DisassociateAccountsOutput, DisassociateAccountsErrorBody]`
- **Error**: `DisassociateAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateAccountsRequest` | `amazon_billing_and_cost_management/models/disassociate_accounts_request.py` |
| `DisassociateAccountsRequestDict` | `amazon_billing_and_cost_management/models/disassociate_accounts_request.py` |
| `DisassociateAccountsOutput` | `amazon_billing_and_cost_management/models/disassociate_accounts_output.py` |
| `DisassociateAccountsErrorBody` | `amazon_billing_and_cost_management/errors/disassociate_accounts_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.disassociate_pricing_rules

- **Route**: `PUT /disassociate-pricing-rules`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def disassociate_pricing_rules(*, body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisassociatePricingRulesOutput`
- **Returns (raw)**: `ApiResult[DisassociatePricingRulesOutput, DisassociatePricingRulesErrorBody]`
- **Error**: `DisassociatePricingRulesErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociatePricingRulesRequest` | `amazon_billing_and_cost_management/models/disassociate_pricing_rules_request.py` |
| `DisassociatePricingRulesRequestDict` | `amazon_billing_and_cost_management/models/disassociate_pricing_rules_request.py` |
| `DisassociatePricingRulesOutput` | `amazon_billing_and_cost_management/models/disassociate_pricing_rules_output.py` |
| `DisassociatePricingRulesErrorBody` | `amazon_billing_and_cost_management/errors/disassociate_pricing_rules_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.get_account_activity

- **Route**: `POST /#GetAccountActivity`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_account_activity(x_amz_target: XAmzTargetGetAccountActivityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountActivityErrorBody]`
- **Error**: `GetAccountActivityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccountActivityOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_account_activity.py` |
| `GetAccountActivityErrorBody` | `amazon_billing_and_cost_management/errors/get_account_activity_error.py` |

### client.operations.get_account_plan_state

- **Route**: `POST /#GetAccountPlanState`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_account_plan_state(x_amz_target: XAmzTargetGetAccountPlanStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountPlanStateErrorBody]`
- **Error**: `GetAccountPlanStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccountPlanStateOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_account_plan_state.py` |
| `GetAccountPlanStateErrorBody` | `amazon_billing_and_cost_management/errors/get_account_plan_state_error.py` |

### client.operations.get_approximate_usage_records

- **Route**: `POST /#GetApproximateUsageRecords`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_approximate_usage_records(x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApproximateUsageRecordsErrorBody]`
- **Error**: `GetApproximateUsageRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApproximateUsageRecordsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_approximate_usage_records.py` |
| `GetApproximateUsageRecordsErrorBody` | `amazon_billing_and_cost_management/errors/get_approximate_usage_records_error.py` |

### client.operations.get_attribute_values

- **Route**: `POST /#GetAttributeValues`
- **Auth**: `sigv4`
- **Server**: `server_api_pricing_region_amazonaws_com`
- **Signature**: `def get_attribute_values(x_amz_target: XAmzTargetGetAttributeValuesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAttributeValuesErrorBody]`
- **Error**: `GetAttributeValuesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAttributeValuesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_attribute_values.py` |
| `GetAttributeValuesErrorBody` | `amazon_billing_and_cost_management/errors/get_attribute_values_error.py` |

### client.operations.get_billing_group_cost_report

- **Route**: `POST /get-billing-group-cost-report`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def get_billing_group_cost_report(*, body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBillingGroupCostReportOutput`
- **Returns (raw)**: `ApiResult[GetBillingGroupCostReportOutput, GetBillingGroupCostReportErrorBody]`
- **Error**: `GetBillingGroupCostReportErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBillingGroupCostReportRequest` | `amazon_billing_and_cost_management/models/get_billing_group_cost_report_request.py` |
| `GetBillingGroupCostReportRequestDict` | `amazon_billing_and_cost_management/models/get_billing_group_cost_report_request.py` |
| `GetBillingGroupCostReportOutput` | `amazon_billing_and_cost_management/models/get_billing_group_cost_report_output.py` |
| `GetBillingGroupCostReportErrorBody` | `amazon_billing_and_cost_management/errors/get_billing_group_cost_report_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.get_billing_preferences

- **Route**: `POST /#GetBillingPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_billing_preferences(x_amz_target: XAmzTargetGetBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBillingPreferencesErrorBody]`
- **Error**: `GetBillingPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBillingPreferencesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_billing_preferences.py` |
| `GetBillingPreferencesErrorBody` | `amazon_billing_and_cost_management/errors/get_billing_preferences_error.py` |

### client.operations.get_billing_transfer_preference

- **Route**: `POST /get-billing-transfer-preference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def get_billing_transfer_preference(*, body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBillingTransferPreferenceOutput`
- **Returns (raw)**: `ApiResult[GetBillingTransferPreferenceOutput, GetBillingTransferPreferenceErrorBody]`
- **Error**: `GetBillingTransferPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBillingTransferPreferenceRequest` | `amazon_billing_and_cost_management/models/get_billing_transfer_preference_request.py` |
| `GetBillingTransferPreferenceRequestDict` | `amazon_billing_and_cost_management/models/get_billing_transfer_preference_request.py` |
| `GetBillingTransferPreferenceOutput` | `amazon_billing_and_cost_management/models/get_billing_transfer_preference_output.py` |
| `GetBillingTransferPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/get_billing_transfer_preference_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.get_commitment_purchase_analysis

- **Route**: `POST /#GetCommitmentPurchaseAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_commitment_purchase_analysis(x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommitmentPurchaseAnalysisErrorBody]`
- **Error**: `GetCommitmentPurchaseAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCommitmentPurchaseAnalysisOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_commitment_purchase_analysis.py` |
| `GetCommitmentPurchaseAnalysisErrorBody` | `amazon_billing_and_cost_management/errors/get_commitment_purchase_analysis_error.py` |

### client.operations.get_contract_information

- **Route**: `POST /#GetContractInformation`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_contract_information(x_amz_target: XAmzTargetGetContractInformationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContractInformationErrorBody]`
- **Error**: `GetContractInformationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContractInformationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_contract_information.py` |
| `GetContractInformationErrorBody` | `amazon_billing_and_cost_management/errors/get_contract_information_error.py` |

### client.operations.get_cost_and_usage_comparisons

- **Route**: `POST /#GetCostAndUsageComparisons`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_and_usage_comparisons(x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostAndUsageComparisonsErrorBody]`
- **Error**: `GetCostAndUsageComparisonsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCostAndUsageComparisonsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_and_usage_comparisons.py` |
| `GetCostAndUsageComparisonsErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_and_usage_comparisons_error.py` |

### client.operations.get_cost_comparison_drivers

- **Route**: `POST /#GetCostComparisonDrivers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_comparison_drivers(x_amz_target: XAmzTargetGetCostComparisonDriversOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostComparisonDriversErrorBody]`
- **Error**: `GetCostComparisonDriversErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCostComparisonDriversOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_cost_comparison_drivers.py` |
| `GetCostComparisonDriversErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_comparison_drivers_error.py` |

### client.operations.get_credit_allocation_history

- **Route**: `POST /#GetCreditAllocationHistory`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_credit_allocation_history(x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCreditAllocationHistoryErrorBody]`
- **Error**: `GetCreditAllocationHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCreditAllocationHistoryOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_credit_allocation_history.py` |
| `GetCreditAllocationHistoryErrorBody` | `amazon_billing_and_cost_management/errors/get_credit_allocation_history_error.py` |

### client.operations.get_credits

- **Route**: `POST /#GetCredits`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_credits(x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCreditsErrorBody]`
- **Error**: `GetCreditsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCreditsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_credits.py` |
| `GetCreditsErrorBody` | `amazon_billing_and_cost_management/errors/get_credits_error.py` |

### client.operations.get_enterprise_support_charge_summary

- **Route**: `POST /#GetEnterpriseSupportChargeSummary`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_enterprise_support_charge_summary(x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEnterpriseSupportChargeSummaryErrorBody]`
- **Error**: `GetEnterpriseSupportChargeSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEnterpriseSupportChargeSummaryOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_enterprise_support_charge_summary.py` |
| `GetEnterpriseSupportChargeSummaryErrorBody` | `amazon_billing_and_cost_management/errors/get_enterprise_support_charge_summary_error.py` |

### client.operations.get_enterprise_support_contract_details

- **Route**: `POST /#GetEnterpriseSupportContractDetails`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_enterprise_support_contract_details(x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEnterpriseSupportContractDetailsErrorBody]`
- **Error**: `GetEnterpriseSupportContractDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEnterpriseSupportContractDetailsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_enterprise_support_contract_details.py` |
| `GetEnterpriseSupportContractDetailsErrorBody` | `amazon_billing_and_cost_management/errors/get_enterprise_support_contract_details_error.py` |

### client.operations.get_execution

- **Route**: `POST /#GetExecution`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def get_execution(x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetExecutionErrorBody]`
- **Error**: `GetExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetExecutionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_execution.py` |
| `GetExecutionErrorBody` | `amazon_billing_and_cost_management/errors/get_execution_error.py` |

### client.operations.get_free_tier_usage

- **Route**: `POST /#GetFreeTierUsage`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_free_tier_usage(x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetFreeTierUsageErrorBody]`
- **Error**: `GetFreeTierUsageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetFreeTierUsageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_free_tier_usage.py` |
| `GetFreeTierUsageErrorBody` | `amazon_billing_and_cost_management/errors/get_free_tier_usage_error.py` |

### client.operations.get_invoice_pdf

- **Route**: `POST /#GetInvoicePDF`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def get_invoice_pdf(x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInvoicePdfErrorBody]`
- **Error**: `GetInvoicePdfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInvoicePdfOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_invoice_pdf.py` |
| `GetInvoicePdfErrorBody` | `amazon_billing_and_cost_management/errors/get_invoice_pdf_error.py` |

### client.operations.get_preferences

- **Route**: `POST /#GetPreferences`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def get_preferences(x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPreferencesErrorBody]`
- **Error**: `GetPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPreferencesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_preferences.py` |
| `GetPreferencesErrorBody` | `amazon_billing_and_cost_management/errors/get_preferences_error.py` |

### client.operations.get_price_list_file_url

- **Route**: `POST /#GetPriceListFileUrl`
- **Auth**: `sigv4`
- **Server**: `server_api_pricing_region_amazonaws_com`
- **Signature**: `def get_price_list_file_url(x_amz_target: XAmzTargetGetPriceListFileUrlOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPriceListFileUrlErrorBody]`
- **Error**: `GetPriceListFileUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPriceListFileUrlOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_price_list_file_url.py` |
| `GetPriceListFileUrlErrorBody` | `amazon_billing_and_cost_management/errors/get_price_list_file_url_error.py` |

### client.operations.get_products

- **Route**: `POST /#GetProducts`
- **Auth**: `sigv4`
- **Server**: `server_api_pricing_region_amazonaws_com`
- **Signature**: `def get_products(x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProductsErrorBody]`
- **Error**: `GetProductsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProductsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_products.py` |
| `GetProductsErrorBody` | `amazon_billing_and_cost_management/errors/get_products_error.py` |

### client.operations.get_reservation_coverage

- **Route**: `POST /#GetReservationCoverage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_reservation_coverage(x_amz_target: XAmzTargetGetReservationCoverageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetReservationCoverageErrorBody]`
- **Error**: `GetReservationCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetReservationCoverageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_coverage.py` |
| `GetReservationCoverageErrorBody` | `amazon_billing_and_cost_management/errors/get_reservation_coverage_error.py` |

### client.operations.get_reservation_utilization

- **Route**: `POST /#GetReservationUtilization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_reservation_utilization(x_amz_target: XAmzTargetGetReservationUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetReservationUtilizationErrorBody]`
- **Error**: `GetReservationUtilizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetReservationUtilizationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_reservation_utilization.py` |
| `GetReservationUtilizationErrorBody` | `amazon_billing_and_cost_management/errors/get_reservation_utilization_error.py` |

### client.operations.get_resource_policy

- **Route**: `POST /#GetResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def get_resource_policy(x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourcePolicyOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_resource_policy.py` |
| `GetResourcePolicyErrorBody` | `amazon_billing_and_cost_management/errors/get_resource_policy_error.py` |

### client.operations.get_savings_plan_purchase_recommendation_details

- **Route**: `POST /#GetSavingsPlanPurchaseRecommendationDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_savings_plan_purchase_recommendation_details(x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSavingsPlanPurchaseRecommendationDetailsErrorBody]`
- **Error**: `GetSavingsPlanPurchaseRecommendationDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plan_purchase_recommendation_details.py` |
| `GetSavingsPlanPurchaseRecommendationDetailsErrorBody` | `amazon_billing_and_cost_management/errors/get_savings_plan_purchase_recommendation_details_error.py` |

### client.operations.get_savings_plans_coverage

- **Route**: `POST /#GetSavingsPlansCoverage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_savings_plans_coverage(x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSavingsPlansCoverageErrorBody]`
- **Error**: `GetSavingsPlansCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSavingsPlansCoverageOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_coverage.py` |
| `GetSavingsPlansCoverageErrorBody` | `amazon_billing_and_cost_management/errors/get_savings_plans_coverage_error.py` |

### client.operations.get_savings_plans_utilization

- **Route**: `POST /#GetSavingsPlansUtilization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_savings_plans_utilization(x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSavingsPlansUtilizationErrorBody]`
- **Error**: `GetSavingsPlansUtilizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSavingsPlansUtilizationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_utilization.py` |
| `GetSavingsPlansUtilizationErrorBody` | `amazon_billing_and_cost_management/errors/get_savings_plans_utilization_error.py` |

### client.operations.get_savings_plans_utilization_details

- **Route**: `POST /#GetSavingsPlansUtilizationDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_savings_plans_utilization_details(x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSavingsPlansUtilizationDetailsErrorBody]`
- **Error**: `GetSavingsPlansUtilizationDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSavingsPlansUtilizationDetailsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_savings_plans_utilization_details.py` |
| `GetSavingsPlansUtilizationDetailsErrorBody` | `amazon_billing_and_cost_management/errors/get_savings_plans_utilization_details_error.py` |

### client.operations.get_table

- **Route**: `POST /#GetTable`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def get_table(x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTableErrorBody]`
- **Error**: `GetTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTableOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_table.py` |
| `GetTableErrorBody` | `amazon_billing_and_cost_management/errors/get_table_error.py` |

### client.operations.get_tax_exemption_types

- **Route**: `POST /GetTaxExemptionTypes`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def get_tax_exemption_types(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetTaxExemptionTypesResponse`
- **Returns (raw)**: `ApiResult[GetTaxExemptionTypesResponse, GetTaxExemptionTypesErrorBody]`
- **Error**: `GetTaxExemptionTypesErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaxExemptionTypesResponse` | `amazon_billing_and_cost_management/models/get_tax_exemption_types_response.py` |
| `GetTaxExemptionTypesErrorBody` | `amazon_billing_and_cost_management/errors/get_tax_exemption_types_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.get_tax_inheritance

- **Route**: `POST /GetTaxInheritance`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def get_tax_inheritance(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetTaxInheritanceResponse`
- **Returns (raw)**: `ApiResult[GetTaxInheritanceResponse, GetTaxInheritanceErrorBody]`
- **Error**: `GetTaxInheritanceErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaxInheritanceResponse` | `amazon_billing_and_cost_management/models/get_tax_inheritance_response.py` |
| `GetTaxInheritanceErrorBody` | `amazon_billing_and_cost_management/errors/get_tax_inheritance_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.get_tax_registration

- **Route**: `POST /GetTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def get_tax_registration(*, body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetTaxRegistrationResponse`
- **Returns (raw)**: `ApiResult[GetTaxRegistrationResponse, GetTaxRegistrationErrorBody]`
- **Error**: `GetTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/get_tax_registration_request.py` |
| `GetTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/get_tax_registration_request.py` |
| `GetTaxRegistrationResponse` | `amazon_billing_and_cost_management/models/get_tax_registration_response.py` |
| `GetTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/get_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.get_tax_registration_document

- **Route**: `POST /GetTaxRegistrationDocument`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def get_tax_registration_document(*, body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetTaxRegistrationDocumentResponse`
- **Returns (raw)**: `ApiResult[GetTaxRegistrationDocumentResponse, GetTaxRegistrationDocumentErrorBody]`
- **Error**: `GetTaxRegistrationDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaxRegistrationDocumentRequest` | `amazon_billing_and_cost_management/models/get_tax_registration_document_request.py` |
| `GetTaxRegistrationDocumentRequestDict` | `amazon_billing_and_cost_management/models/get_tax_registration_document_request.py` |
| `GetTaxRegistrationDocumentResponse` | `amazon_billing_and_cost_management/models/get_tax_registration_document_response.py` |
| `GetTaxRegistrationDocumentErrorBody` | `amazon_billing_and_cost_management/errors/get_tax_registration_document_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.list_account_activities

- **Route**: `POST /#ListAccountActivities`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_account_activities(x_amz_target: XAmzTargetListAccountActivitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountActivitiesErrorBody]`
- **Error**: `ListAccountActivitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountActivitiesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_account_activities.py` |
| `ListAccountActivitiesErrorBody` | `amazon_billing_and_cost_management/errors/list_account_activities_error.py` |

### client.operations.list_account_associations

- **Route**: `POST /list-account-associations`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_account_associations(*, body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAccountAssociationsOutput`
- **Returns (raw)**: `ApiResult[ListAccountAssociationsOutput, ListAccountAssociationsErrorBody]`
- **Error**: `ListAccountAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAccountAssociationsRequest` | `amazon_billing_and_cost_management/models/list_account_associations_request.py` |
| `ListAccountAssociationsRequestDict` | `amazon_billing_and_cost_management/models/list_account_associations_request.py` |
| `ListAccountAssociationsOutput` | `amazon_billing_and_cost_management/models/list_account_associations_output.py` |
| `ListAccountAssociationsErrorBody` | `amazon_billing_and_cost_management/errors/list_account_associations_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_bill_estimate_commitments

- **Route**: `POST /#ListBillEstimateCommitments`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_estimate_commitments(x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillEstimateCommitmentsErrorBody]`
- **Error**: `ListBillEstimateCommitmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillEstimateCommitmentsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_commitments.py` |
| `ListBillEstimateCommitmentsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_estimate_commitments_error.py` |

### client.operations.list_bill_estimate_input_commitment_modifications

- **Route**: `POST /#ListBillEstimateInputCommitmentModifications`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_estimate_input_commitment_modifications(x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillEstimateInputCommitmentModificationsErrorBody]`
- **Error**: `ListBillEstimateInputCommitmentModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillEstimateInputCommitmentModificationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_input_commitment_modifications.py` |
| `ListBillEstimateInputCommitmentModificationsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_estimate_input_commitment_modifications_error.py` |

### client.operations.list_bill_estimate_input_usage_modifications

- **Route**: `POST /#ListBillEstimateInputUsageModifications`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_estimate_input_usage_modifications(x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillEstimateInputUsageModificationsErrorBody]`
- **Error**: `ListBillEstimateInputUsageModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillEstimateInputUsageModificationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_input_usage_modifications.py` |
| `ListBillEstimateInputUsageModificationsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_estimate_input_usage_modifications_error.py` |

### client.operations.list_bill_estimate_line_items

- **Route**: `POST /#ListBillEstimateLineItems`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_bill_estimate_api`
- **Signature**: `def list_bill_estimate_line_items(x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillEstimateLineItemsErrorBody]`
- **Error**: `ListBillEstimateLineItemsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillEstimateLineItemsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_bill_estimate_line_items.py` |
| `ListBillEstimateLineItemsErrorBody` | `amazon_billing_and_cost_management/errors/list_bill_estimate_line_items_error.py` |

### client.operations.list_billing_group_cost_reports

- **Route**: `POST /list-billing-group-cost-reports`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_billing_group_cost_reports(*, body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListBillingGroupCostReportsOutput`
- **Returns (raw)**: `ApiResult[ListBillingGroupCostReportsOutput, ListBillingGroupCostReportsErrorBody]`
- **Error**: `ListBillingGroupCostReportsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBillingGroupCostReportsRequest` | `amazon_billing_and_cost_management/models/list_billing_group_cost_reports_request.py` |
| `ListBillingGroupCostReportsRequestDict` | `amazon_billing_and_cost_management/models/list_billing_group_cost_reports_request.py` |
| `ListBillingGroupCostReportsOutput` | `amazon_billing_and_cost_management/models/list_billing_group_cost_reports_output.py` |
| `ListBillingGroupCostReportsErrorBody` | `amazon_billing_and_cost_management/errors/list_billing_group_cost_reports_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_billing_groups

- **Route**: `POST /list-billing-groups`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_billing_groups(*, body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListBillingGroupsOutput`
- **Returns (raw)**: `ApiResult[ListBillingGroupsOutput, ListBillingGroupsErrorBody]`
- **Error**: `ListBillingGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBillingGroupsRequest` | `amazon_billing_and_cost_management/models/list_billing_groups_request.py` |
| `ListBillingGroupsRequestDict` | `amazon_billing_and_cost_management/models/list_billing_groups_request.py` |
| `ListBillingGroupsOutput` | `amazon_billing_and_cost_management/models/list_billing_groups_output.py` |
| `ListBillingGroupsErrorBody` | `amazon_billing_and_cost_management/errors/list_billing_groups_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_billing_view_segments

- **Route**: `POST /#ListBillingViewSegments`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_billing_view_segments(x_amz_target: XAmzTargetListBillingViewSegmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBillingViewSegmentsErrorBody]`
- **Error**: `ListBillingViewSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBillingViewSegmentsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_billing_view_segments.py` |
| `ListBillingViewSegmentsErrorBody` | `amazon_billing_and_cost_management/errors/list_billing_view_segments_error.py` |

### client.operations.list_business_support_account_charges

- **Route**: `POST /#ListBusinessSupportAccountCharges`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_business_support_account_charges(x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBusinessSupportAccountChargesErrorBody]`
- **Error**: `ListBusinessSupportAccountChargesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBusinessSupportAccountChargesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_business_support_account_charges.py` |
| `ListBusinessSupportAccountChargesErrorBody` | `amazon_billing_and_cost_management/errors/list_business_support_account_charges_error.py` |

### client.operations.list_business_support_subscription_history

- **Route**: `POST /#ListBusinessSupportSubscriptionHistory`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_business_support_subscription_history(x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBusinessSupportSubscriptionHistoryErrorBody]`
- **Error**: `ListBusinessSupportSubscriptionHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBusinessSupportSubscriptionHistoryOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_business_support_subscription_history.py` |
| `ListBusinessSupportSubscriptionHistoryErrorBody` | `amazon_billing_and_cost_management/errors/list_business_support_subscription_history_error.py` |

### client.operations.list_commitment_purchase_analyses

- **Route**: `POST /#ListCommitmentPurchaseAnalyses`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_commitment_purchase_analyses(x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCommitmentPurchaseAnalysesErrorBody]`
- **Error**: `ListCommitmentPurchaseAnalysesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCommitmentPurchaseAnalysesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_commitment_purchase_analyses.py` |
| `ListCommitmentPurchaseAnalysesErrorBody` | `amazon_billing_and_cost_management/errors/list_commitment_purchase_analyses_error.py` |

### client.operations.list_contractual_investment_summaries

- **Route**: `POST /#ListContractualInvestmentSummaries`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_contractual_investment_summaries(x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContractualInvestmentSummariesErrorBody]`
- **Error**: `ListContractualInvestmentSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContractualInvestmentSummariesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investment_summaries.py` |
| `ListContractualInvestmentSummariesErrorBody` | `amazon_billing_and_cost_management/errors/list_contractual_investment_summaries_error.py` |

### client.operations.list_contractual_investments

- **Route**: `POST /#ListContractualInvestments`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_contractual_investments(x_amz_target: XAmzTargetListContractualInvestmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContractualInvestmentsErrorBody]`
- **Error**: `ListContractualInvestmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContractualInvestmentsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_contractual_investments.py` |
| `ListContractualInvestmentsErrorBody` | `amazon_billing_and_cost_management/errors/list_contractual_investments_error.py` |

### client.operations.list_cost_allocation_tag_backfill_history

- **Route**: `POST /#ListCostAllocationTagBackfillHistory`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cost_allocation_tag_backfill_history(x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCostAllocationTagBackfillHistoryErrorBody]`
- **Error**: `ListCostAllocationTagBackfillHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCostAllocationTagBackfillHistoryOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_allocation_tag_backfill_history.py` |
| `ListCostAllocationTagBackfillHistoryErrorBody` | `amazon_billing_and_cost_management/errors/list_cost_allocation_tag_backfill_history_error.py` |

### client.operations.list_cost_category_resource_associations

- **Route**: `POST /#ListCostCategoryResourceAssociations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_cost_category_resource_associations(x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCostCategoryResourceAssociationsErrorBody]`
- **Error**: `ListCostCategoryResourceAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCostCategoryResourceAssociationsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_cost_category_resource_associations.py` |
| `ListCostCategoryResourceAssociationsErrorBody` | `amazon_billing_and_cost_management/errors/list_cost_category_resource_associations_error.py` |

### client.operations.list_custom_line_item_versions

- **Route**: `POST /list-custom-line-item-versions`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_custom_line_item_versions(*, body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCustomLineItemVersionsOutput`
- **Returns (raw)**: `ApiResult[ListCustomLineItemVersionsOutput, ListCustomLineItemVersionsErrorBody]`
- **Error**: `ListCustomLineItemVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCustomLineItemVersionsRequest` | `amazon_billing_and_cost_management/models/list_custom_line_item_versions_request.py` |
| `ListCustomLineItemVersionsRequestDict` | `amazon_billing_and_cost_management/models/list_custom_line_item_versions_request.py` |
| `ListCustomLineItemVersionsOutput` | `amazon_billing_and_cost_management/models/list_custom_line_item_versions_output.py` |
| `ListCustomLineItemVersionsErrorBody` | `amazon_billing_and_cost_management/errors/list_custom_line_item_versions_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_custom_line_items

- **Route**: `POST /list-custom-line-items`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_custom_line_items(*, body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListCustomLineItemsOutput`
- **Returns (raw)**: `ApiResult[ListCustomLineItemsOutput, ListCustomLineItemsErrorBody]`
- **Error**: `ListCustomLineItemsErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCustomLineItemsRequest` | `amazon_billing_and_cost_management/models/list_custom_line_items_request.py` |
| `ListCustomLineItemsRequestDict` | `amazon_billing_and_cost_management/models/list_custom_line_items_request.py` |
| `ListCustomLineItemsOutput` | `amazon_billing_and_cost_management/models/list_custom_line_items_output.py` |
| `ListCustomLineItemsErrorBody` | `amazon_billing_and_cost_management/errors/list_custom_line_items_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_efficiency_metrics

- **Route**: `POST /#ListEfficiencyMetrics`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def list_efficiency_metrics(x_amz_target: XAmzTargetListEfficiencyMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEfficiencyMetricsErrorBody]`
- **Error**: `ListEfficiencyMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEfficiencyMetricsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_efficiency_metrics.py` |
| `ListEfficiencyMetricsErrorBody` | `amazon_billing_and_cost_management/errors/list_efficiency_metrics_error.py` |

### client.operations.list_enrollment_statuses

- **Route**: `POST /#ListEnrollmentStatuses`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def list_enrollment_statuses(x_amz_target: XAmzTargetListEnrollmentStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEnrollmentStatusesErrorBody]`
- **Error**: `ListEnrollmentStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEnrollmentStatusesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_enrollment_statuses.py` |
| `ListEnrollmentStatusesErrorBody` | `amazon_billing_and_cost_management/errors/list_enrollment_statuses_error.py` |

### client.operations.list_enterprise_support_linked_account_charges

- **Route**: `POST /#ListEnterpriseSupportLinkedAccountCharges`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def list_enterprise_support_linked_account_charges(x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEnterpriseSupportLinkedAccountChargesErrorBody]`
- **Error**: `ListEnterpriseSupportLinkedAccountChargesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_enterprise_support_linked_account_charges.py` |
| `ListEnterpriseSupportLinkedAccountChargesErrorBody` | `amazon_billing_and_cost_management/errors/list_enterprise_support_linked_account_charges_error.py` |

### client.operations.list_executions

- **Route**: `POST /#ListExecutions`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def list_executions(x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExecutionsErrorBody]`
- **Error**: `ListExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExecutionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_executions.py` |
| `ListExecutionsErrorBody` | `amazon_billing_and_cost_management/errors/list_executions_error.py` |

### client.operations.list_invoice_summaries

- **Route**: `POST /#ListInvoiceSummaries`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def list_invoice_summaries(x_amz_target: XAmzTargetListInvoiceSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInvoiceSummariesErrorBody]`
- **Error**: `ListInvoiceSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInvoiceSummariesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_invoice_summaries.py` |
| `ListInvoiceSummariesErrorBody` | `amazon_billing_and_cost_management/errors/list_invoice_summaries_error.py` |

### client.operations.list_price_lists

- **Route**: `POST /#ListPriceLists`
- **Auth**: `sigv4`
- **Server**: `server_api_pricing_region_amazonaws_com`
- **Signature**: `def list_price_lists(x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPriceListsErrorBody]`
- **Error**: `ListPriceListsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPriceListsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_price_lists.py` |
| `ListPriceListsErrorBody` | `amazon_billing_and_cost_management/errors/list_price_lists_error.py` |

### client.operations.list_pricing_plans

- **Route**: `POST /list-pricing-plans`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_pricing_plans(*, body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPricingPlansOutput`
- **Returns (raw)**: `ApiResult[ListPricingPlansOutput, ListPricingPlansErrorBody]`
- **Error**: `ListPricingPlansErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPricingPlansRequest` | `amazon_billing_and_cost_management/models/list_pricing_plans_request.py` |
| `ListPricingPlansRequestDict` | `amazon_billing_and_cost_management/models/list_pricing_plans_request.py` |
| `ListPricingPlansOutput` | `amazon_billing_and_cost_management/models/list_pricing_plans_output.py` |
| `ListPricingPlansErrorBody` | `amazon_billing_and_cost_management/errors/list_pricing_plans_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_pricing_plans_associated_with_pricing_rule

- **Route**: `POST /list-pricing-plans-associated-with-pricing-rule`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_pricing_plans_associated_with_pricing_rule(*, body: ListPricingPlansAssociatedWithPricingRuleRequest | ListPricingPlansAssociatedWithPricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPricingPlansAssociatedWithPricingRuleOutput`
- **Returns (raw)**: `ApiResult[ListPricingPlansAssociatedWithPricingRuleOutput, ListPricingPlansAssociatedWithPricingRuleErrorBody]`
- **Error**: `ListPricingPlansAssociatedWithPricingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPricingPlansAssociatedWithPricingRuleRequest` | `amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_request.py` |
| `ListPricingPlansAssociatedWithPricingRuleRequestDict` | `amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_request.py` |
| `ListPricingPlansAssociatedWithPricingRuleOutput` | `amazon_billing_and_cost_management/models/list_pricing_plans_associated_with_pricing_rule_output.py` |
| `ListPricingPlansAssociatedWithPricingRuleErrorBody` | `amazon_billing_and_cost_management/errors/list_pricing_plans_associated_with_pricing_rule_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_pricing_rules

- **Route**: `POST /list-pricing-rules`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_pricing_rules(*, body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPricingRulesOutput`
- **Returns (raw)**: `ApiResult[ListPricingRulesOutput, ListPricingRulesErrorBody]`
- **Error**: `ListPricingRulesErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPricingRulesRequest` | `amazon_billing_and_cost_management/models/list_pricing_rules_request.py` |
| `ListPricingRulesRequestDict` | `amazon_billing_and_cost_management/models/list_pricing_rules_request.py` |
| `ListPricingRulesOutput` | `amazon_billing_and_cost_management/models/list_pricing_rules_output.py` |
| `ListPricingRulesErrorBody` | `amazon_billing_and_cost_management/errors/list_pricing_rules_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_pricing_rules_associated_to_pricing_plan

- **Route**: `POST /list-pricing-rules-associated-to-pricing-plan`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_pricing_rules_associated_to_pricing_plan(*, body: ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListPricingRulesAssociatedToPricingPlanOutput`
- **Returns (raw)**: `ApiResult[ListPricingRulesAssociatedToPricingPlanOutput, ListPricingRulesAssociatedToPricingPlanErrorBody]`
- **Error**: `ListPricingRulesAssociatedToPricingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPricingRulesAssociatedToPricingPlanRequest` | `amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_request.py` |
| `ListPricingRulesAssociatedToPricingPlanRequestDict` | `amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_request.py` |
| `ListPricingRulesAssociatedToPricingPlanOutput` | `amazon_billing_and_cost_management/models/list_pricing_rules_associated_to_pricing_plan_output.py` |
| `ListPricingRulesAssociatedToPricingPlanErrorBody` | `amazon_billing_and_cost_management/errors/list_pricing_rules_associated_to_pricing_plan_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_procurement_portal_suppliers

- **Route**: `POST /#ListProcurementPortalSuppliers`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def list_procurement_portal_suppliers(x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProcurementPortalSuppliersErrorBody]`
- **Error**: `ListProcurementPortalSuppliersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProcurementPortalSuppliersOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portal_suppliers.py` |
| `ListProcurementPortalSuppliersErrorBody` | `amazon_billing_and_cost_management/errors/list_procurement_portal_suppliers_error.py` |

### client.operations.list_procurement_portals

- **Route**: `POST /#ListProcurementPortals`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def list_procurement_portals(x_amz_target: XAmzTargetListProcurementPortalsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProcurementPortalsErrorBody]`
- **Error**: `ListProcurementPortalsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProcurementPortalsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_procurement_portals.py` |
| `ListProcurementPortalsErrorBody` | `amazon_billing_and_cost_management/errors/list_procurement_portals_error.py` |

### client.operations.list_recommendation_summaries

- **Route**: `POST /#ListRecommendationSummaries`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def list_recommendation_summaries(x_amz_target: XAmzTargetListRecommendationSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRecommendationSummariesErrorBody]`
- **Error**: `ListRecommendationSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRecommendationSummariesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommendation_summaries.py` |
| `ListRecommendationSummariesErrorBody` | `amazon_billing_and_cost_management/errors/list_recommendation_summaries_error.py` |

### client.operations.list_recommended_actions

- **Route**: `POST /#ListRecommendedActions`
- **Auth**: `sigv4`
- **Server**: `denary`
- **Signature**: `def list_recommended_actions(x_amz_target: XAmzTargetListRecommendedActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRecommendedActionsErrorBody]`
- **Error**: `ListRecommendedActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRecommendedActionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_recommended_actions.py` |
| `ListRecommendedActionsErrorBody` | `amazon_billing_and_cost_management/errors/list_recommended_actions_error.py` |

### client.operations.list_resources_associated_to_custom_line_item

- **Route**: `POST /list-resources-associated-to-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def list_resources_associated_to_custom_line_item(*, body: ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListResourcesAssociatedToCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[ListResourcesAssociatedToCustomLineItemOutput, ListResourcesAssociatedToCustomLineItemErrorBody]`
- **Error**: `ListResourcesAssociatedToCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListResourcesAssociatedToCustomLineItemRequest` | `amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_request.py` |
| `ListResourcesAssociatedToCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_request.py` |
| `ListResourcesAssociatedToCustomLineItemOutput` | `amazon_billing_and_cost_management/models/list_resources_associated_to_custom_line_item_output.py` |
| `ListResourcesAssociatedToCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/list_resources_associated_to_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.list_savings_plans_purchase_recommendation_generation

- **Route**: `POST /#ListSavingsPlansPurchaseRecommendationGeneration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_savings_plans_purchase_recommendation_generation(x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSavingsPlansPurchaseRecommendationGenerationErrorBody]`
- **Error**: `ListSavingsPlansPurchaseRecommendationGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_savings_plans_purchase_recommendation_generation.py` |
| `ListSavingsPlansPurchaseRecommendationGenerationErrorBody` | `amazon_billing_and_cost_management/errors/list_savings_plans_purchase_recommendation_generation_error.py` |

### client.operations.list_supplemental_tax_registrations

- **Route**: `POST /ListSupplementalTaxRegistrations`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def list_supplemental_tax_registrations(*, body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListSupplementalTaxRegistrationsResponse`
- **Returns (raw)**: `ApiResult[ListSupplementalTaxRegistrationsResponse, ListSupplementalTaxRegistrationsErrorBody]`
- **Error**: `ListSupplementalTaxRegistrationsErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSupplementalTaxRegistrationsRequest` | `amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_request.py` |
| `ListSupplementalTaxRegistrationsRequestDict` | `amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_request.py` |
| `ListSupplementalTaxRegistrationsResponse` | `amazon_billing_and_cost_management/models/list_supplemental_tax_registrations_response.py` |
| `ListSupplementalTaxRegistrationsErrorBody` | `amazon_billing_and_cost_management/errors/list_supplemental_tax_registrations_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.list_tables

- **Route**: `POST /#ListTables`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_export_api`
- **Signature**: `def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTablesErrorBody]`
- **Error**: `ListTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTablesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_list_tables.py` |
| `ListTablesErrorBody` | `amazon_billing_and_cost_management/errors/list_tables_error.py` |

### client.operations.list_tax_exemptions

- **Route**: `POST /ListTaxExemptions`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def list_tax_exemptions(*, body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTaxExemptionsResponse`
- **Returns (raw)**: `ApiResult[ListTaxExemptionsResponse, ListTaxExemptionsErrorBody]`
- **Error**: `ListTaxExemptionsErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTaxExemptionsRequest` | `amazon_billing_and_cost_management/models/list_tax_exemptions_request.py` |
| `ListTaxExemptionsRequestDict` | `amazon_billing_and_cost_management/models/list_tax_exemptions_request.py` |
| `ListTaxExemptionsResponse` | `amazon_billing_and_cost_management/models/list_tax_exemptions_response.py` |
| `ListTaxExemptionsErrorBody` | `amazon_billing_and_cost_management/errors/list_tax_exemptions_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.list_tax_registrations

- **Route**: `POST /ListTaxRegistrations`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def list_tax_registrations(*, body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTaxRegistrationsResponse`
- **Returns (raw)**: `ApiResult[ListTaxRegistrationsResponse, ListTaxRegistrationsErrorBody]`
- **Error**: `ListTaxRegistrationsErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTaxRegistrationsRequest` | `amazon_billing_and_cost_management/models/list_tax_registrations_request.py` |
| `ListTaxRegistrationsRequestDict` | `amazon_billing_and_cost_management/models/list_tax_registrations_request.py` |
| `ListTaxRegistrationsResponse` | `amazon_billing_and_cost_management/models/list_tax_registrations_response.py` |
| `ListTaxRegistrationsErrorBody` | `amazon_billing_and_cost_management/errors/list_tax_registrations_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.provide_anomaly_feedback

- **Route**: `POST /#ProvideAnomalyFeedback`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provide_anomaly_feedback(x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ProvideAnomalyFeedbackErrorBody]`
- **Error**: `ProvideAnomalyFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceOperationsApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_operations_api.py` |
| `ProvideAnomalyFeedbackErrorBody` | `amazon_billing_and_cost_management/errors/provide_anomaly_feedback_error.py` |

### client.operations.put_supplemental_tax_registration

- **Route**: `POST /PutSupplementalTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def put_supplemental_tax_registration(*, body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutSupplementalTaxRegistrationResponse`
- **Returns (raw)**: `ApiResult[PutSupplementalTaxRegistrationResponse, PutSupplementalTaxRegistrationErrorBody]`
- **Error**: `PutSupplementalTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutSupplementalTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/put_supplemental_tax_registration_request.py` |
| `PutSupplementalTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/put_supplemental_tax_registration_request.py` |
| `PutSupplementalTaxRegistrationResponse` | `amazon_billing_and_cost_management/models/put_supplemental_tax_registration_response.py` |
| `PutSupplementalTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/put_supplemental_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.put_tax_exemption

- **Route**: `POST /PutTaxExemption`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def put_tax_exemption(*, body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutTaxExemptionResponse`
- **Returns (raw)**: `ApiResult[PutTaxExemptionResponse, PutTaxExemptionErrorBody]`
- **Error**: `PutTaxExemptionErrorBody` — **Case A (typed)**
- **Error arms**: `AttachmentUploadException` [400] · `AccessDeniedException` [401] · `TaxResourceNotFoundException` [404] · `CaseCreationLimitExceededException` [413] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutTaxExemptionRequest` | `amazon_billing_and_cost_management/models/put_tax_exemption_request.py` |
| `PutTaxExemptionRequestDict` | `amazon_billing_and_cost_management/models/put_tax_exemption_request.py` |
| `PutTaxExemptionResponse` | `amazon_billing_and_cost_management/models/put_tax_exemption_response.py` |
| `PutTaxExemptionErrorBody` | `amazon_billing_and_cost_management/errors/put_tax_exemption_error.py` |
| `AttachmentUploadException` | `amazon_billing_and_cost_management/models/attachment_upload_exception.py` |
| `AccessDeniedException` | `amazon_billing_and_cost_management/models/access_denied_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `CaseCreationLimitExceededException` | `amazon_billing_and_cost_management/models/case_creation_limit_exceeded_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.put_tax_inheritance

- **Route**: `POST /PutTaxInheritance`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def put_tax_inheritance(*, body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutTaxInheritanceErrorBody]`
- **Error**: `PutTaxInheritanceErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxResourceNotFoundException` [404] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTaxInheritanceResponse` | `amazon_billing_and_cost_management/models/get_tax_inheritance_response.py` |
| `GetTaxInheritanceResponseDict` | `amazon_billing_and_cost_management/models/get_tax_inheritance_response.py` |
| `PutTaxInheritanceErrorBody` | `amazon_billing_and_cost_management/errors/put_tax_inheritance_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxResourceNotFoundException` | `amazon_billing_and_cost_management/models/tax_resource_not_found_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.put_tax_registration

- **Route**: `POST /PutTaxRegistration`
- **Auth**: `sigv4`
- **Server**: `server_tax_region_amazonaws_com`
- **Signature**: `def put_tax_registration(*, body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutTaxRegistrationResponse`
- **Returns (raw)**: `ApiResult[PutTaxRegistrationResponse, PutTaxRegistrationErrorBody]`
- **Error**: `PutTaxRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `TaxValidationException` [400] · `TaxConflictException` [409] · `TaxInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutTaxRegistrationRequest` | `amazon_billing_and_cost_management/models/put_tax_registration_request.py` |
| `PutTaxRegistrationRequestDict` | `amazon_billing_and_cost_management/models/put_tax_registration_request.py` |
| `PutTaxRegistrationResponse` | `amazon_billing_and_cost_management/models/put_tax_registration_response.py` |
| `PutTaxRegistrationErrorBody` | `amazon_billing_and_cost_management/errors/put_tax_registration_error.py` |
| `TaxValidationException` | `amazon_billing_and_cost_management/models/tax_validation_exception.py` |
| `TaxConflictException` | `amazon_billing_and_cost_management/models/tax_conflict_exception.py` |
| `TaxInternalServerException` | `amazon_billing_and_cost_management/models/tax_internal_server_exception.py` |

### client.operations.redeem_credits

- **Route**: `POST /#RedeemCredits`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def redeem_credits(x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RedeemCreditsErrorBody]`
- **Error**: `RedeemCreditsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRedeemCreditsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_redeem_credits.py` |
| `RedeemCreditsErrorBody` | `amazon_billing_and_cost_management/errors/redeem_credits_error.py` |

### client.operations.return_savings_plan

- **Route**: `POST /ReturnSavingsPlan`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def return_savings_plan(*, body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ReturnSavingsPlanResponse`
- **Returns (raw)**: `ApiResult[ReturnSavingsPlanResponse, ReturnSavingsPlanErrorBody]`
- **Error**: `ReturnSavingsPlanErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansServiceQuotaExceededException` [402] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReturnSavingsPlanRequest` | `amazon_billing_and_cost_management/models/return_savings_plan_request.py` |
| `ReturnSavingsPlanRequestDict` | `amazon_billing_and_cost_management/models/return_savings_plan_request.py` |
| `ReturnSavingsPlanResponse` | `amazon_billing_and_cost_management/models/return_savings_plan_response.py` |
| `ReturnSavingsPlanErrorBody` | `amazon_billing_and_cost_management/errors/return_savings_plan_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansServiceQuotaExceededException` | `amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.send_procurement_portal_validation

- **Route**: `POST /#SendProcurementPortalValidation`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def send_procurement_portal_validation(x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendProcurementPortalValidationErrorBody]`
- **Error**: `SendProcurementPortalValidationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSendProcurementPortalValidationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_send_procurement_portal_validation.py` |
| `SendProcurementPortalValidationErrorBody` | `amazon_billing_and_cost_management/errors/send_procurement_portal_validation_error.py` |

### client.operations.start_commitment_purchase_analysis

- **Route**: `POST /#StartCommitmentPurchaseAnalysis`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_commitment_purchase_analysis(x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartCommitmentPurchaseAnalysisErrorBody]`
- **Error**: `StartCommitmentPurchaseAnalysisErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartCommitmentPurchaseAnalysisOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_start_commitment_purchase_analysis.py` |
| `StartCommitmentPurchaseAnalysisErrorBody` | `amazon_billing_and_cost_management/errors/start_commitment_purchase_analysis_error.py` |

### client.operations.start_cost_allocation_tag_backfill

- **Route**: `POST /#StartCostAllocationTagBackfill`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_cost_allocation_tag_backfill(x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartCostAllocationTagBackfillErrorBody]`
- **Error**: `StartCostAllocationTagBackfillErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartCostAllocationTagBackfillOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_start_cost_allocation_tag_backfill.py` |
| `StartCostAllocationTagBackfillErrorBody` | `amazon_billing_and_cost_management/errors/start_cost_allocation_tag_backfill_error.py` |

### client.operations.start_savings_plans_purchase_recommendation_generation

- **Route**: `POST /#StartSavingsPlansPurchaseRecommendationGeneration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_savings_plans_purchase_recommendation_generation(x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSavingsPlansPurchaseRecommendationGenerationErrorBody]`
- **Error**: `StartSavingsPlansPurchaseRecommendationGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_start_savings_plans_purchase_recommendation_generation.py` |
| `StartSavingsPlansPurchaseRecommendationGenerationErrorBody` | `amazon_billing_and_cost_management/errors/start_savings_plans_purchase_recommendation_generation_error.py` |

### client.operations.tag_resource

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_billing_and_cost_management/models/tags_request.py` |
| `TagsRequestDict` | `amazon_billing_and_cost_management/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_billing_and_cost_management/errors/tag_resource_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.tag_resource_aws_cost_explorer_service_operations_api

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource_aws_cost_explorer_service_operations_api(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceAwsCostExplorerServiceOperationsApiErrorBody]`
- **Error**: `TagResourceAwsCostExplorerServiceOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceAwsCostExplorerServiceOperationsApiErrorBody` | `amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_error.py` |

### client.operations.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu

- **Route**: `POST /TagResource`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(*, body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody]`
- **Error**: `TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansServiceQuotaExceededException` [402] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagResourceRequestTagResource` | `amazon_billing_and_cost_management/models/tag_resource_request_tag_resource.py` |
| `TagResourceRequestTagResourceDict` | `amazon_billing_and_cost_management/models/tag_resource_request_tag_resource.py` |
| `TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody` | `amazon_billing_and_cost_management/errors/tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansServiceQuotaExceededException` | `amazon_billing_and_cost_management/models/savingsplans_service_quota_exceeded_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.untag_resource

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_billing_and_cost_management/errors/untag_resource_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.untag_resource_aws_cost_explorer_service_operations_api

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource_aws_cost_explorer_service_operations_api(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceAwsCostExplorerServiceOperationsApiErrorBody]`
- **Error**: `UntagResourceAwsCostExplorerServiceOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceAwsCostExplorerServiceOperationsApiErrorBody` | `amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_error.py` |

### client.operations.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl

- **Route**: `POST /UntagResource`
- **Auth**: `sigv4`
- **Server**: `server_savingsplans_region_amazonaws_com`
- **Signature**: `def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(*, body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody]`
- **Error**: `UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody` — **Case A (typed)**
- **Error arms**: `SavingsplansValidationException` [400] · `SavingsplansResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceRequestUntagResource` | `amazon_billing_and_cost_management/models/untag_resource_request_untag_resource.py` |
| `UntagResourceRequestUntagResourceDict` | `amazon_billing_and_cost_management/models/untag_resource_request_untag_resource.py` |
| `UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody` | `amazon_billing_and_cost_management/errors/untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error.py` |
| `SavingsplansValidationException` | `amazon_billing_and_cost_management/models/savingsplans_validation_exception.py` |
| `SavingsplansResourceNotFoundException` | `amazon_billing_and_cost_management/models/savingsplans_resource_not_found_exception.py` |
| `InternalServerException` | `amazon_billing_and_cost_management/models/internal_server_exception.py` |

### client.operations.update_billing_group

- **Route**: `POST /update-billing-group`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def update_billing_group(*, body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateBillingGroupOutput`
- **Returns (raw)**: `ApiResult[UpdateBillingGroupOutput, UpdateBillingGroupErrorBody]`
- **Error**: `UpdateBillingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateBillingGroupRequest` | `amazon_billing_and_cost_management/models/update_billing_group_request.py` |
| `UpdateBillingGroupRequestDict` | `amazon_billing_and_cost_management/models/update_billing_group_request.py` |
| `UpdateBillingGroupOutput` | `amazon_billing_and_cost_management/models/update_billing_group_output.py` |
| `UpdateBillingGroupErrorBody` | `amazon_billing_and_cost_management/errors/update_billing_group_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.update_billing_preferences

- **Route**: `POST /#UpdateBillingPreferences`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_billing_view_api`
- **Signature**: `def update_billing_preferences(x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateBillingPreferencesErrorBody]`
- **Error**: `UpdateBillingPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateBillingPreferencesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_billing_preferences.py` |
| `UpdateBillingPreferencesErrorBody` | `amazon_billing_and_cost_management/errors/update_billing_preferences_error.py` |

### client.operations.update_billing_transfer_preference

- **Route**: `PUT /update-billing-transfer-preference`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def update_billing_transfer_preference(*, x_amzn_client_token: str | None = None, body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `UpdateBillingTransferPreferenceOutput`
- **Returns (raw)**: `ApiResult[UpdateBillingTransferPreferenceOutput, UpdateBillingTransferPreferenceErrorBody]`
- **Error**: `UpdateBillingTransferPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateBillingTransferPreferenceRequest` | `amazon_billing_and_cost_management/models/update_billing_transfer_preference_request.py` |
| `UpdateBillingTransferPreferenceRequestDict` | `amazon_billing_and_cost_management/models/update_billing_transfer_preference_request.py` |
| `UpdateBillingTransferPreferenceOutput` | `amazon_billing_and_cost_management/models/update_billing_transfer_preference_output.py` |
| `UpdateBillingTransferPreferenceErrorBody` | `amazon_billing_and_cost_management/errors/update_billing_transfer_preference_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.update_cost_allocation_tags_status

- **Route**: `POST /#UpdateCostAllocationTagsStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_cost_allocation_tags_status(x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCostAllocationTagsStatusErrorBody]`
- **Error**: `UpdateCostAllocationTagsStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCostAllocationTagsStatusOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_cost_allocation_tags_status.py` |
| `UpdateCostAllocationTagsStatusErrorBody` | `amazon_billing_and_cost_management/errors/update_cost_allocation_tags_status_error.py` |

### client.operations.update_custom_line_item

- **Route**: `POST /update-custom-line-item`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def update_custom_line_item(*, body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateCustomLineItemOutput`
- **Returns (raw)**: `ApiResult[UpdateCustomLineItemOutput, UpdateCustomLineItemErrorBody]`
- **Error**: `UpdateCustomLineItemErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateCustomLineItemRequest` | `amazon_billing_and_cost_management/models/update_custom_line_item_request.py` |
| `UpdateCustomLineItemRequestDict` | `amazon_billing_and_cost_management/models/update_custom_line_item_request.py` |
| `UpdateCustomLineItemOutput` | `amazon_billing_and_cost_management/models/update_custom_line_item_output.py` |
| `UpdateCustomLineItemErrorBody` | `amazon_billing_and_cost_management/errors/update_custom_line_item_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.update_enrollment_status

- **Route**: `POST /#UpdateEnrollmentStatus`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def update_enrollment_status(x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEnrollmentStatusErrorBody]`
- **Error**: `UpdateEnrollmentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEnrollmentStatusOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_enrollment_status.py` |
| `UpdateEnrollmentStatusErrorBody` | `amazon_billing_and_cost_management/errors/update_enrollment_status_error.py` |

### client.operations.update_preferences

- **Route**: `POST /#UpdatePreferences`
- **Auth**: `sigv4`
- **Server**: `septenary`
- **Signature**: `def update_preferences(x_amz_target: XAmzTargetUpdatePreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePreferencesErrorBody]`
- **Error**: `UpdatePreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePreferencesOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_preferences.py` |
| `UpdatePreferencesErrorBody` | `amazon_billing_and_cost_management/errors/update_preferences_error.py` |

### client.operations.update_pricing_plan

- **Route**: `PUT /update-pricing-plan`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def update_pricing_plan(*, body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePricingPlanOutput`
- **Returns (raw)**: `ApiResult[UpdatePricingPlanOutput, UpdatePricingPlanErrorBody]`
- **Error**: `UpdatePricingPlanErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdatePricingPlanRequest` | `amazon_billing_and_cost_management/models/update_pricing_plan_request.py` |
| `UpdatePricingPlanRequestDict` | `amazon_billing_and_cost_management/models/update_pricing_plan_request.py` |
| `UpdatePricingPlanOutput` | `amazon_billing_and_cost_management/models/update_pricing_plan_output.py` |
| `UpdatePricingPlanErrorBody` | `amazon_billing_and_cost_management/errors/update_pricing_plan_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.update_pricing_rule

- **Route**: `PUT /update-pricing-rule`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_operations_api`
- **Signature**: `def update_pricing_rule(*, body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdatePricingRuleOutput`
- **Returns (raw)**: `ApiResult[UpdatePricingRuleOutput, UpdatePricingRuleErrorBody]`
- **Error**: `UpdatePricingRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BillingconductorValidationException` [400] · `BillingconductorAccessDeniedException` [403] · `BillingconductorResourceNotFoundException` [404] · `BillingconductorConflictException` [409] · `BillingconductorThrottlingException` [429] · `BillingconductorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdatePricingRuleRequest` | `amazon_billing_and_cost_management/models/update_pricing_rule_request.py` |
| `UpdatePricingRuleRequestDict` | `amazon_billing_and_cost_management/models/update_pricing_rule_request.py` |
| `UpdatePricingRuleOutput` | `amazon_billing_and_cost_management/models/update_pricing_rule_output.py` |
| `UpdatePricingRuleErrorBody` | `amazon_billing_and_cost_management/errors/update_pricing_rule_error.py` |
| `BillingconductorValidationException` | `amazon_billing_and_cost_management/models/billingconductor_validation_exception.py` |
| `BillingconductorAccessDeniedException` | `amazon_billing_and_cost_management/models/billingconductor_access_denied_exception.py` |
| `BillingconductorResourceNotFoundException` | `amazon_billing_and_cost_management/models/billingconductor_resource_not_found_exception.py` |
| `BillingconductorConflictException` | `amazon_billing_and_cost_management/models/billingconductor_conflict_exception.py` |
| `BillingconductorThrottlingException` | `amazon_billing_and_cost_management/models/billingconductor_throttling_exception.py` |
| `BillingconductorInternalServerException` | `amazon_billing_and_cost_management/models/billingconductor_internal_server_exception.py` |

### client.operations.update_procurement_portal_preference_status

- **Route**: `POST /#UpdateProcurementPortalPreferenceStatus`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def update_procurement_portal_preference_status(x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProcurementPortalPreferenceStatusErrorBody]`
- **Error**: `UpdateProcurementPortalPreferenceStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_procurement_portal_preference_status.py` |
| `UpdateProcurementPortalPreferenceStatusErrorBody` | `amazon_billing_and_cost_management/errors/update_procurement_portal_preference_status_error.py` |

### client.operations.upgrade_account_plan

- **Route**: `POST /#UpgradeAccountPlan`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def upgrade_account_plan(x_amz_target: XAmzTargetUpgradeAccountPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpgradeAccountPlanErrorBody]`
- **Error**: `UpgradeAccountPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpgradeAccountPlanOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_upgrade_account_plan.py` |
| `UpgradeAccountPlanErrorBody` | `amazon_billing_and_cost_management/errors/upgrade_account_plan_error.py` |

### client.operations.verify_procurement_portal_validation

- **Route**: `POST /#VerifyProcurementPortalValidation`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_invoice_unit_api`
- **Signature**: `def verify_procurement_portal_validation(x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyProcurementPortalValidationErrorBody]`
- **Error**: `VerifyProcurementPortalValidationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyProcurementPortalValidationOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_verify_procurement_portal_validation.py` |
| `VerifyProcurementPortalValidationErrorBody` | `amazon_billing_and_cost_management/errors/verify_procurement_portal_validation_error.py` |

