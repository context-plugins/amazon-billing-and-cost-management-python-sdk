from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_accounts_error import AssociateAccountsErrorBody, associate_accounts_error_mapper
from ..errors.associate_pricing_rules_error import AssociatePricingRulesErrorBody, associate_pricing_rules_error_mapper
from ..errors.batch_associate_resources_to_custom_line_item_error import (
    BatchAssociateResourcesToCustomLineItemErrorBody,
    batch_associate_resources_to_custom_line_item_error_mapper,
)
from ..errors.batch_delete_tax_registration_error import (
    BatchDeleteTaxRegistrationErrorBody,
    batch_delete_tax_registration_error_mapper,
)
from ..errors.batch_disassociate_resources_from_custom_line_item_error import (
    BatchDisassociateResourcesFromCustomLineItemErrorBody,
    batch_disassociate_resources_from_custom_line_item_error_mapper,
)
from ..errors.batch_get_invoice_profile_error import (
    BatchGetInvoiceProfileErrorBody,
    batch_get_invoice_profile_error_mapper,
)
from ..errors.batch_get_tax_exemptions_error import (
    BatchGetTaxExemptionsErrorBody,
    batch_get_tax_exemptions_error_mapper,
)
from ..errors.batch_put_tax_registration_error import (
    BatchPutTaxRegistrationErrorBody,
    batch_put_tax_registration_error_mapper,
)
from ..errors.create_billing_group_error import CreateBillingGroupErrorBody, create_billing_group_error_mapper
from ..errors.create_custom_line_item_error import CreateCustomLineItemErrorBody, create_custom_line_item_error_mapper
from ..errors.create_pricing_plan_error import CreatePricingPlanErrorBody, create_pricing_plan_error_mapper
from ..errors.create_pricing_rule_error import CreatePricingRuleErrorBody, create_pricing_rule_error_mapper
from ..errors.create_savings_plan_error import CreateSavingsPlanErrorBody, create_savings_plan_error_mapper
from ..errors.delete_billing_group_error import DeleteBillingGroupErrorBody, delete_billing_group_error_mapper
from ..errors.delete_custom_line_item_error import DeleteCustomLineItemErrorBody, delete_custom_line_item_error_mapper
from ..errors.delete_pricing_plan_error import DeletePricingPlanErrorBody, delete_pricing_plan_error_mapper
from ..errors.delete_pricing_rule_error import DeletePricingRuleErrorBody, delete_pricing_rule_error_mapper
from ..errors.delete_queued_savings_plan_error import (
    DeleteQueuedSavingsPlanErrorBody,
    delete_queued_savings_plan_error_mapper,
)
from ..errors.delete_supplemental_tax_registration_error import (
    DeleteSupplementalTaxRegistrationErrorBody,
    delete_supplemental_tax_registration_error_mapper,
)
from ..errors.delete_tax_registration_error import DeleteTaxRegistrationErrorBody, delete_tax_registration_error_mapper
from ..errors.describe_budget_action_histories_error import (
    DescribeBudgetActionHistoriesErrorBody,
    describe_budget_action_histories_error_mapper,
)
from ..errors.describe_budget_notifications_for_account_error import (
    DescribeBudgetNotificationsForAccountErrorBody,
    describe_budget_notifications_for_account_error_mapper,
)
from ..errors.describe_budget_performance_history_error import (
    DescribeBudgetPerformanceHistoryErrorBody,
    describe_budget_performance_history_error_mapper,
)
from ..errors.describe_savings_plan_rates_error import (
    DescribeSavingsPlanRatesErrorBody,
    describe_savings_plan_rates_error_mapper,
)
from ..errors.describe_savings_plans_error import DescribeSavingsPlansErrorBody, describe_savings_plans_error_mapper
from ..errors.describe_savings_plans_offering_rates_error import (
    DescribeSavingsPlansOfferingRatesErrorBody,
    describe_savings_plans_offering_rates_error_mapper,
)
from ..errors.describe_savings_plans_offerings_error import (
    DescribeSavingsPlansOfferingsErrorBody,
    describe_savings_plans_offerings_error_mapper,
)
from ..errors.describe_services_error import DescribeServicesErrorBody, describe_services_error_mapper
from ..errors.disassociate_accounts_error import DisassociateAccountsErrorBody, disassociate_accounts_error_mapper
from ..errors.disassociate_pricing_rules_error import (
    DisassociatePricingRulesErrorBody,
    disassociate_pricing_rules_error_mapper,
)
from ..errors.get_account_activity_error import GetAccountActivityErrorBody, get_account_activity_error_mapper
from ..errors.get_account_plan_state_error import GetAccountPlanStateErrorBody, get_account_plan_state_error_mapper
from ..errors.get_approximate_usage_records_error import (
    GetApproximateUsageRecordsErrorBody,
    get_approximate_usage_records_error_mapper,
)
from ..errors.get_attribute_values_error import GetAttributeValuesErrorBody, get_attribute_values_error_mapper
from ..errors.get_billing_group_cost_report_error import (
    GetBillingGroupCostReportErrorBody,
    get_billing_group_cost_report_error_mapper,
)
from ..errors.get_billing_preferences_error import GetBillingPreferencesErrorBody, get_billing_preferences_error_mapper
from ..errors.get_billing_transfer_preference_error import (
    GetBillingTransferPreferenceErrorBody,
    get_billing_transfer_preference_error_mapper,
)
from ..errors.get_commitment_purchase_analysis_error import (
    GetCommitmentPurchaseAnalysisErrorBody,
    get_commitment_purchase_analysis_error_mapper,
)
from ..errors.get_contract_information_error import (
    GetContractInformationErrorBody,
    get_contract_information_error_mapper,
)
from ..errors.get_cost_and_usage_comparisons_error import (
    GetCostAndUsageComparisonsErrorBody,
    get_cost_and_usage_comparisons_error_mapper,
)
from ..errors.get_cost_comparison_drivers_error import (
    GetCostComparisonDriversErrorBody,
    get_cost_comparison_drivers_error_mapper,
)
from ..errors.get_credit_allocation_history_error import (
    GetCreditAllocationHistoryErrorBody,
    get_credit_allocation_history_error_mapper,
)
from ..errors.get_credits_error import GetCreditsErrorBody, get_credits_error_mapper
from ..errors.get_enterprise_support_charge_summary_error import (
    GetEnterpriseSupportChargeSummaryErrorBody,
    get_enterprise_support_charge_summary_error_mapper,
)
from ..errors.get_enterprise_support_contract_details_error import (
    GetEnterpriseSupportContractDetailsErrorBody,
    get_enterprise_support_contract_details_error_mapper,
)
from ..errors.get_execution_error import GetExecutionErrorBody, get_execution_error_mapper
from ..errors.get_free_tier_usage_error import GetFreeTierUsageErrorBody, get_free_tier_usage_error_mapper
from ..errors.get_invoice_pdf_error import GetInvoicePdfErrorBody, get_invoice_pdf_error_mapper
from ..errors.get_preferences_error import GetPreferencesErrorBody, get_preferences_error_mapper
from ..errors.get_price_list_file_url_error import GetPriceListFileUrlErrorBody, get_price_list_file_url_error_mapper
from ..errors.get_products_error import GetProductsErrorBody, get_products_error_mapper
from ..errors.get_reservation_coverage_error import (
    GetReservationCoverageErrorBody,
    get_reservation_coverage_error_mapper,
)
from ..errors.get_reservation_utilization_error import (
    GetReservationUtilizationErrorBody,
    get_reservation_utilization_error_mapper,
)
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.get_savings_plan_purchase_recommendation_details_error import (
    GetSavingsPlanPurchaseRecommendationDetailsErrorBody,
    get_savings_plan_purchase_recommendation_details_error_mapper,
)
from ..errors.get_savings_plans_coverage_error import (
    GetSavingsPlansCoverageErrorBody,
    get_savings_plans_coverage_error_mapper,
)
from ..errors.get_savings_plans_utilization_details_error import (
    GetSavingsPlansUtilizationDetailsErrorBody,
    get_savings_plans_utilization_details_error_mapper,
)
from ..errors.get_savings_plans_utilization_error import (
    GetSavingsPlansUtilizationErrorBody,
    get_savings_plans_utilization_error_mapper,
)
from ..errors.get_table_error import GetTableErrorBody, get_table_error_mapper
from ..errors.get_tax_exemption_types_error import GetTaxExemptionTypesErrorBody, get_tax_exemption_types_error_mapper
from ..errors.get_tax_inheritance_error import GetTaxInheritanceErrorBody, get_tax_inheritance_error_mapper
from ..errors.get_tax_registration_document_error import (
    GetTaxRegistrationDocumentErrorBody,
    get_tax_registration_document_error_mapper,
)
from ..errors.get_tax_registration_error import GetTaxRegistrationErrorBody, get_tax_registration_error_mapper
from ..errors.list_account_activities_error import ListAccountActivitiesErrorBody, list_account_activities_error_mapper
from ..errors.list_account_associations_error import (
    ListAccountAssociationsErrorBody,
    list_account_associations_error_mapper,
)
from ..errors.list_bill_estimate_commitments_error import (
    ListBillEstimateCommitmentsErrorBody,
    list_bill_estimate_commitments_error_mapper,
)
from ..errors.list_bill_estimate_input_commitment_modifications_error import (
    ListBillEstimateInputCommitmentModificationsErrorBody,
    list_bill_estimate_input_commitment_modifications_error_mapper,
)
from ..errors.list_bill_estimate_input_usage_modifications_error import (
    ListBillEstimateInputUsageModificationsErrorBody,
    list_bill_estimate_input_usage_modifications_error_mapper,
)
from ..errors.list_bill_estimate_line_items_error import (
    ListBillEstimateLineItemsErrorBody,
    list_bill_estimate_line_items_error_mapper,
)
from ..errors.list_billing_group_cost_reports_error import (
    ListBillingGroupCostReportsErrorBody,
    list_billing_group_cost_reports_error_mapper,
)
from ..errors.list_billing_groups_error import ListBillingGroupsErrorBody, list_billing_groups_error_mapper
from ..errors.list_billing_view_segments_error import (
    ListBillingViewSegmentsErrorBody,
    list_billing_view_segments_error_mapper,
)
from ..errors.list_business_support_account_charges_error import (
    ListBusinessSupportAccountChargesErrorBody,
    list_business_support_account_charges_error_mapper,
)
from ..errors.list_business_support_subscription_history_error import (
    ListBusinessSupportSubscriptionHistoryErrorBody,
    list_business_support_subscription_history_error_mapper,
)
from ..errors.list_commitment_purchase_analyses_error import (
    ListCommitmentPurchaseAnalysesErrorBody,
    list_commitment_purchase_analyses_error_mapper,
)
from ..errors.list_contractual_investment_summaries_error import (
    ListContractualInvestmentSummariesErrorBody,
    list_contractual_investment_summaries_error_mapper,
)
from ..errors.list_contractual_investments_error import (
    ListContractualInvestmentsErrorBody,
    list_contractual_investments_error_mapper,
)
from ..errors.list_cost_allocation_tag_backfill_history_error import (
    ListCostAllocationTagBackfillHistoryErrorBody,
    list_cost_allocation_tag_backfill_history_error_mapper,
)
from ..errors.list_cost_category_resource_associations_error import (
    ListCostCategoryResourceAssociationsErrorBody,
    list_cost_category_resource_associations_error_mapper,
)
from ..errors.list_custom_line_item_versions_error import (
    ListCustomLineItemVersionsErrorBody,
    list_custom_line_item_versions_error_mapper,
)
from ..errors.list_custom_line_items_error import ListCustomLineItemsErrorBody, list_custom_line_items_error_mapper
from ..errors.list_efficiency_metrics_error import ListEfficiencyMetricsErrorBody, list_efficiency_metrics_error_mapper
from ..errors.list_enrollment_statuses_error import (
    ListEnrollmentStatusesErrorBody,
    list_enrollment_statuses_error_mapper,
)
from ..errors.list_enterprise_support_linked_account_charges_error import (
    ListEnterpriseSupportLinkedAccountChargesErrorBody,
    list_enterprise_support_linked_account_charges_error_mapper,
)
from ..errors.list_executions_error import ListExecutionsErrorBody, list_executions_error_mapper
from ..errors.list_invoice_summaries_error import ListInvoiceSummariesErrorBody, list_invoice_summaries_error_mapper
from ..errors.list_price_lists_error import ListPriceListsErrorBody, list_price_lists_error_mapper
from ..errors.list_pricing_plans_associated_with_pricing_rule_error import (
    ListPricingPlansAssociatedWithPricingRuleErrorBody,
    list_pricing_plans_associated_with_pricing_rule_error_mapper,
)
from ..errors.list_pricing_plans_error import ListPricingPlansErrorBody, list_pricing_plans_error_mapper
from ..errors.list_pricing_rules_associated_to_pricing_plan_error import (
    ListPricingRulesAssociatedToPricingPlanErrorBody,
    list_pricing_rules_associated_to_pricing_plan_error_mapper,
)
from ..errors.list_pricing_rules_error import ListPricingRulesErrorBody, list_pricing_rules_error_mapper
from ..errors.list_procurement_portal_suppliers_error import (
    ListProcurementPortalSuppliersErrorBody,
    list_procurement_portal_suppliers_error_mapper,
)
from ..errors.list_procurement_portals_error import (
    ListProcurementPortalsErrorBody,
    list_procurement_portals_error_mapper,
)
from ..errors.list_recommendation_summaries_error import (
    ListRecommendationSummariesErrorBody,
    list_recommendation_summaries_error_mapper,
)
from ..errors.list_recommended_actions_error import (
    ListRecommendedActionsErrorBody,
    list_recommended_actions_error_mapper,
)
from ..errors.list_resources_associated_to_custom_line_item_error import (
    ListResourcesAssociatedToCustomLineItemErrorBody,
    list_resources_associated_to_custom_line_item_error_mapper,
)
from ..errors.list_savings_plans_purchase_recommendation_generation_error import (
    ListSavingsPlansPurchaseRecommendationGenerationErrorBody,
    list_savings_plans_purchase_recommendation_generation_error_mapper,
)
from ..errors.list_supplemental_tax_registrations_error import (
    ListSupplementalTaxRegistrationsErrorBody,
    list_supplemental_tax_registrations_error_mapper,
)
from ..errors.list_tables_error import ListTablesErrorBody, list_tables_error_mapper
from ..errors.list_tax_exemptions_error import ListTaxExemptionsErrorBody, list_tax_exemptions_error_mapper
from ..errors.list_tax_registrations_error import ListTaxRegistrationsErrorBody, list_tax_registrations_error_mapper
from ..errors.provide_anomaly_feedback_error import (
    ProvideAnomalyFeedbackErrorBody,
    provide_anomaly_feedback_error_mapper,
)
from ..errors.put_supplemental_tax_registration_error import (
    PutSupplementalTaxRegistrationErrorBody,
    put_supplemental_tax_registration_error_mapper,
)
from ..errors.put_tax_exemption_error import PutTaxExemptionErrorBody, put_tax_exemption_error_mapper
from ..errors.put_tax_inheritance_error import PutTaxInheritanceErrorBody, put_tax_inheritance_error_mapper
from ..errors.put_tax_registration_error import PutTaxRegistrationErrorBody, put_tax_registration_error_mapper
from ..errors.redeem_credits_error import RedeemCreditsErrorBody, redeem_credits_error_mapper
from ..errors.return_savings_plan_error import ReturnSavingsPlanErrorBody, return_savings_plan_error_mapper
from ..errors.send_procurement_portal_validation_error import (
    SendProcurementPortalValidationErrorBody,
    send_procurement_portal_validation_error_mapper,
)
from ..errors.start_commitment_purchase_analysis_error import (
    StartCommitmentPurchaseAnalysisErrorBody,
    start_commitment_purchase_analysis_error_mapper,
)
from ..errors.start_cost_allocation_tag_backfill_error import (
    StartCostAllocationTagBackfillErrorBody,
    start_cost_allocation_tag_backfill_error_mapper,
)
from ..errors.start_savings_plans_purchase_recommendation_generation_error import (
    StartSavingsPlansPurchaseRecommendationGenerationErrorBody,
    start_savings_plans_purchase_recommendation_generation_error_mapper,
)
from ..errors.tag_resource_aws_cost_explorer_service_operations_api_error import (
    TagResourceAwsCostExplorerServiceOperationsApiErrorBody,
    tag_resource_aws_cost_explorer_service_operations_api_error_mapper,
)
from ..errors.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error import (
    TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody,
    tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_aws_cost_explorer_service_operations_api_error import (
    UntagResourceAwsCostExplorerServiceOperationsApiErrorBody,
    untag_resource_aws_cost_explorer_service_operations_api_error_mapper,
)
from ..errors.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error import (
    UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody,
    untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_billing_group_error import UpdateBillingGroupErrorBody, update_billing_group_error_mapper
from ..errors.update_billing_preferences_error import (
    UpdateBillingPreferencesErrorBody,
    update_billing_preferences_error_mapper,
)
from ..errors.update_billing_transfer_preference_error import (
    UpdateBillingTransferPreferenceErrorBody,
    update_billing_transfer_preference_error_mapper,
)
from ..errors.update_cost_allocation_tags_status_error import (
    UpdateCostAllocationTagsStatusErrorBody,
    update_cost_allocation_tags_status_error_mapper,
)
from ..errors.update_custom_line_item_error import UpdateCustomLineItemErrorBody, update_custom_line_item_error_mapper
from ..errors.update_enrollment_status_error import (
    UpdateEnrollmentStatusErrorBody,
    update_enrollment_status_error_mapper,
)
from ..errors.update_preferences_error import UpdatePreferencesErrorBody, update_preferences_error_mapper
from ..errors.update_pricing_plan_error import UpdatePricingPlanErrorBody, update_pricing_plan_error_mapper
from ..errors.update_pricing_rule_error import UpdatePricingRuleErrorBody, update_pricing_rule_error_mapper
from ..errors.update_procurement_portal_preference_status_error import (
    UpdateProcurementPortalPreferenceStatusErrorBody,
    update_procurement_portal_preference_status_error_mapper,
)
from ..errors.upgrade_account_plan_error import UpgradeAccountPlanErrorBody, upgrade_account_plan_error_mapper
from ..errors.verify_procurement_portal_validation_error import (
    VerifyProcurementPortalValidationErrorBody,
    verify_procurement_portal_validation_error_mapper,
)
from ..models.associate_accounts_output import AssociateAccountsOutput
from ..models.associate_accounts_request import AssociateAccountsRequest, AssociateAccountsRequestDict
from ..models.associate_pricing_rules_output import AssociatePricingRulesOutput
from ..models.associate_pricing_rules_request import AssociatePricingRulesRequest, AssociatePricingRulesRequestDict
from ..models.batch_associate_resources_to_custom_line_item_output import BatchAssociateResourcesToCustomLineItemOutput
from ..models.batch_associate_resources_to_custom_line_item_request import (
    BatchAssociateResourcesToCustomLineItemRequest,
    BatchAssociateResourcesToCustomLineItemRequestDict,
)
from ..models.batch_delete_tax_registration_request import (
    BatchDeleteTaxRegistrationRequest,
    BatchDeleteTaxRegistrationRequestDict,
)
from ..models.batch_delete_tax_registration_response import BatchDeleteTaxRegistrationResponse
from ..models.batch_disassociate_resources_from_custom_line_item_output import (
    BatchDisassociateResourcesFromCustomLineItemOutput,
)
from ..models.batch_disassociate_resources_from_custom_line_item_request import (
    BatchDisassociateResourcesFromCustomLineItemRequest,
    BatchDisassociateResourcesFromCustomLineItemRequestDict,
)
from ..models.batch_get_tax_exemptions_request import BatchGetTaxExemptionsRequest, BatchGetTaxExemptionsRequestDict
from ..models.batch_get_tax_exemptions_response import BatchGetTaxExemptionsResponse
from ..models.batch_put_tax_registration_request import (
    BatchPutTaxRegistrationRequest,
    BatchPutTaxRegistrationRequestDict,
)
from ..models.batch_put_tax_registration_response import BatchPutTaxRegistrationResponse
from ..models.create_billing_group_output import CreateBillingGroupOutput
from ..models.create_billing_group_request import CreateBillingGroupRequest, CreateBillingGroupRequestDict
from ..models.create_custom_line_item_output import CreateCustomLineItemOutput
from ..models.create_custom_line_item_request import CreateCustomLineItemRequest, CreateCustomLineItemRequestDict
from ..models.create_pricing_plan_output import CreatePricingPlanOutput
from ..models.create_pricing_plan_request import CreatePricingPlanRequest, CreatePricingPlanRequestDict
from ..models.create_pricing_rule_output import CreatePricingRuleOutput
from ..models.create_pricing_rule_request import CreatePricingRuleRequest, CreatePricingRuleRequestDict
from ..models.create_savings_plan_request import CreateSavingsPlanRequest, CreateSavingsPlanRequestDict
from ..models.create_savings_plan_response import CreateSavingsPlanResponse
from ..models.delete_billing_group_output import DeleteBillingGroupOutput
from ..models.delete_billing_group_request import DeleteBillingGroupRequest, DeleteBillingGroupRequestDict
from ..models.delete_custom_line_item_output import DeleteCustomLineItemOutput
from ..models.delete_custom_line_item_request import DeleteCustomLineItemRequest, DeleteCustomLineItemRequestDict
from ..models.delete_pricing_plan_output import DeletePricingPlanOutput
from ..models.delete_pricing_plan_request import DeletePricingPlanRequest, DeletePricingPlanRequestDict
from ..models.delete_pricing_rule_output import DeletePricingRuleOutput
from ..models.delete_pricing_rule_request import DeletePricingRuleRequest, DeletePricingRuleRequestDict
from ..models.delete_queued_savings_plan_request import (
    DeleteQueuedSavingsPlanRequest,
    DeleteQueuedSavingsPlanRequestDict,
)
from ..models.delete_supplemental_tax_registration_request import (
    DeleteSupplementalTaxRegistrationRequest,
    DeleteSupplementalTaxRegistrationRequestDict,
)
from ..models.delete_tax_registration_request import DeleteTaxRegistrationRequest, DeleteTaxRegistrationRequestDict
from ..models.describe_savings_plan_rates_request import (
    DescribeSavingsPlanRatesRequest,
    DescribeSavingsPlanRatesRequestDict,
)
from ..models.describe_savings_plan_rates_response import DescribeSavingsPlanRatesResponse
from ..models.describe_savings_plans_offering_rates_request import (
    DescribeSavingsPlansOfferingRatesRequest,
    DescribeSavingsPlansOfferingRatesRequestDict,
)
from ..models.describe_savings_plans_offering_rates_response import DescribeSavingsPlansOfferingRatesResponse
from ..models.describe_savings_plans_offerings_request import (
    DescribeSavingsPlansOfferingsRequest,
    DescribeSavingsPlansOfferingsRequestDict,
)
from ..models.describe_savings_plans_offerings_response import DescribeSavingsPlansOfferingsResponse
from ..models.describe_savings_plans_request import DescribeSavingsPlansRequest, DescribeSavingsPlansRequestDict
from ..models.describe_savings_plans_response import DescribeSavingsPlansResponse
from ..models.disassociate_accounts_output import DisassociateAccountsOutput
from ..models.disassociate_accounts_request import DisassociateAccountsRequest, DisassociateAccountsRequestDict
from ..models.disassociate_pricing_rules_output import DisassociatePricingRulesOutput
from ..models.disassociate_pricing_rules_request import (
    DisassociatePricingRulesRequest,
    DisassociatePricingRulesRequestDict,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_operations_api import (
    XAmzTargetAwsCostExplorerServiceOperationsApiOrStr,
)
from ..models.enums.x_amz_target_batch_get_invoice_profile import XAmzTargetBatchGetInvoiceProfileOrStr
from ..models.enums.x_amz_target_describe_budget_action_histories import XAmzTargetDescribeBudgetActionHistoriesOrStr
from ..models.enums.x_amz_target_describe_budget_notifications_for_account import (
    XAmzTargetDescribeBudgetNotificationsForAccountOrStr,
)
from ..models.enums.x_amz_target_describe_budget_performance_history import (
    XAmzTargetDescribeBudgetPerformanceHistoryOrStr,
)
from ..models.enums.x_amz_target_describe_services import XAmzTargetDescribeServicesOrStr
from ..models.enums.x_amz_target_get_account_activity import XAmzTargetGetAccountActivityOrStr
from ..models.enums.x_amz_target_get_account_plan_state import XAmzTargetGetAccountPlanStateOrStr
from ..models.enums.x_amz_target_get_approximate_usage_records import XAmzTargetGetApproximateUsageRecordsOrStr
from ..models.enums.x_amz_target_get_attribute_values import XAmzTargetGetAttributeValuesOrStr
from ..models.enums.x_amz_target_get_billing_preferences import XAmzTargetGetBillingPreferencesOrStr
from ..models.enums.x_amz_target_get_commitment_purchase_analysis import XAmzTargetGetCommitmentPurchaseAnalysisOrStr
from ..models.enums.x_amz_target_get_contract_information import XAmzTargetGetContractInformationOrStr
from ..models.enums.x_amz_target_get_cost_and_usage_comparisons import XAmzTargetGetCostAndUsageComparisonsOrStr
from ..models.enums.x_amz_target_get_cost_comparison_drivers import XAmzTargetGetCostComparisonDriversOrStr
from ..models.enums.x_amz_target_get_credit_allocation_history import XAmzTargetGetCreditAllocationHistoryOrStr
from ..models.enums.x_amz_target_get_credits import XAmzTargetGetCreditsOrStr
from ..models.enums.x_amz_target_get_enterprise_support_charge_summary import (
    XAmzTargetGetEnterpriseSupportChargeSummaryOrStr,
)
from ..models.enums.x_amz_target_get_enterprise_support_contract_details import (
    XAmzTargetGetEnterpriseSupportContractDetailsOrStr,
)
from ..models.enums.x_amz_target_get_execution import XAmzTargetGetExecutionOrStr
from ..models.enums.x_amz_target_get_free_tier_usage import XAmzTargetGetFreeTierUsageOrStr
from ..models.enums.x_amz_target_get_invoice_pdf import XAmzTargetGetInvoicePdfOrStr
from ..models.enums.x_amz_target_get_preferences import XAmzTargetGetPreferencesOrStr
from ..models.enums.x_amz_target_get_price_list_file_url import XAmzTargetGetPriceListFileUrlOrStr
from ..models.enums.x_amz_target_get_products import XAmzTargetGetProductsOrStr
from ..models.enums.x_amz_target_get_reservation_coverage import XAmzTargetGetReservationCoverageOrStr
from ..models.enums.x_amz_target_get_reservation_utilization import XAmzTargetGetReservationUtilizationOrStr
from ..models.enums.x_amz_target_get_resource_policy import XAmzTargetGetResourcePolicyOrStr
from ..models.enums.x_amz_target_get_savings_plan_purchase_recommendation_details import (
    XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr,
)
from ..models.enums.x_amz_target_get_savings_plans_coverage import XAmzTargetGetSavingsPlansCoverageOrStr
from ..models.enums.x_amz_target_get_savings_plans_utilization import XAmzTargetGetSavingsPlansUtilizationOrStr
from ..models.enums.x_amz_target_get_savings_plans_utilization_details import (
    XAmzTargetGetSavingsPlansUtilizationDetailsOrStr,
)
from ..models.enums.x_amz_target_get_table import XAmzTargetGetTableOrStr
from ..models.enums.x_amz_target_list_account_activities import XAmzTargetListAccountActivitiesOrStr
from ..models.enums.x_amz_target_list_bill_estimate_commitments import XAmzTargetListBillEstimateCommitmentsOrStr
from ..models.enums.x_amz_target_list_bill_estimate_input_commitment_modifications import (
    XAmzTargetListBillEstimateInputCommitmentModificationsOrStr,
)
from ..models.enums.x_amz_target_list_bill_estimate_input_usage_modifications import (
    XAmzTargetListBillEstimateInputUsageModificationsOrStr,
)
from ..models.enums.x_amz_target_list_bill_estimate_line_items import XAmzTargetListBillEstimateLineItemsOrStr
from ..models.enums.x_amz_target_list_billing_view_segments import XAmzTargetListBillingViewSegmentsOrStr
from ..models.enums.x_amz_target_list_business_support_account_charges import (
    XAmzTargetListBusinessSupportAccountChargesOrStr,
)
from ..models.enums.x_amz_target_list_business_support_subscription_history import (
    XAmzTargetListBusinessSupportSubscriptionHistoryOrStr,
)
from ..models.enums.x_amz_target_list_commitment_purchase_analyses import XAmzTargetListCommitmentPurchaseAnalysesOrStr
from ..models.enums.x_amz_target_list_contractual_investment_summaries import (
    XAmzTargetListContractualInvestmentSummariesOrStr,
)
from ..models.enums.x_amz_target_list_contractual_investments import XAmzTargetListContractualInvestmentsOrStr
from ..models.enums.x_amz_target_list_cost_allocation_tag_backfill_history import (
    XAmzTargetListCostAllocationTagBackfillHistoryOrStr,
)
from ..models.enums.x_amz_target_list_cost_category_resource_associations import (
    XAmzTargetListCostCategoryResourceAssociationsOrStr,
)
from ..models.enums.x_amz_target_list_efficiency_metrics import XAmzTargetListEfficiencyMetricsOrStr
from ..models.enums.x_amz_target_list_enrollment_statuses import XAmzTargetListEnrollmentStatusesOrStr
from ..models.enums.x_amz_target_list_enterprise_support_linked_account_charges import (
    XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr,
)
from ..models.enums.x_amz_target_list_executions import XAmzTargetListExecutionsOrStr
from ..models.enums.x_amz_target_list_invoice_summaries import XAmzTargetListInvoiceSummariesOrStr
from ..models.enums.x_amz_target_list_price_lists import XAmzTargetListPriceListsOrStr
from ..models.enums.x_amz_target_list_procurement_portal_suppliers import XAmzTargetListProcurementPortalSuppliersOrStr
from ..models.enums.x_amz_target_list_procurement_portals import XAmzTargetListProcurementPortalsOrStr
from ..models.enums.x_amz_target_list_recommendation_summaries import XAmzTargetListRecommendationSummariesOrStr
from ..models.enums.x_amz_target_list_recommended_actions import XAmzTargetListRecommendedActionsOrStr
from ..models.enums.x_amz_target_list_savings_plans_purchase_recommendation_generation import (
    XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr,
)
from ..models.enums.x_amz_target_list_tables import XAmzTargetListTablesOrStr
from ..models.enums.x_amz_target_redeem_credits import XAmzTargetRedeemCreditsOrStr
from ..models.enums.x_amz_target_send_procurement_portal_validation import (
    XAmzTargetSendProcurementPortalValidationOrStr,
)
from ..models.enums.x_amz_target_start_commitment_purchase_analysis import (
    XAmzTargetStartCommitmentPurchaseAnalysisOrStr,
)
from ..models.enums.x_amz_target_start_cost_allocation_tag_backfill import XAmzTargetStartCostAllocationTagBackfillOrStr
from ..models.enums.x_amz_target_start_savings_plans_purchase_recommendation_generation import (
    XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr,
)
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_billing_preferences import XAmzTargetUpdateBillingPreferencesOrStr
from ..models.enums.x_amz_target_update_cost_allocation_tags_status import XAmzTargetUpdateCostAllocationTagsStatusOrStr
from ..models.enums.x_amz_target_update_enrollment_status import XAmzTargetUpdateEnrollmentStatusOrStr
from ..models.enums.x_amz_target_update_preferences import XAmzTargetUpdatePreferencesOrStr
from ..models.enums.x_amz_target_update_procurement_portal_preference_status import (
    XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr,
)
from ..models.enums.x_amz_target_upgrade_account_plan import XAmzTargetUpgradeAccountPlanOrStr
from ..models.enums.x_amz_target_verify_procurement_portal_validation import (
    XAmzTargetVerifyProcurementPortalValidationOrStr,
)
from ..models.get_billing_group_cost_report_output import GetBillingGroupCostReportOutput
from ..models.get_billing_group_cost_report_request import (
    GetBillingGroupCostReportRequest,
    GetBillingGroupCostReportRequestDict,
)
from ..models.get_billing_transfer_preference_output import GetBillingTransferPreferenceOutput
from ..models.get_billing_transfer_preference_request import (
    GetBillingTransferPreferenceRequest,
    GetBillingTransferPreferenceRequestDict,
)
from ..models.get_tax_exemption_types_response import GetTaxExemptionTypesResponse
from ..models.get_tax_inheritance_response import GetTaxInheritanceResponse, GetTaxInheritanceResponseDict
from ..models.get_tax_registration_document_request import (
    GetTaxRegistrationDocumentRequest,
    GetTaxRegistrationDocumentRequestDict,
)
from ..models.get_tax_registration_document_response import GetTaxRegistrationDocumentResponse
from ..models.get_tax_registration_request import GetTaxRegistrationRequest, GetTaxRegistrationRequestDict
from ..models.get_tax_registration_response import GetTaxRegistrationResponse
from ..models.list_account_associations_output import ListAccountAssociationsOutput
from ..models.list_account_associations_request import (
    ListAccountAssociationsRequest,
    ListAccountAssociationsRequestDict,
)
from ..models.list_billing_group_cost_reports_output import ListBillingGroupCostReportsOutput
from ..models.list_billing_group_cost_reports_request import (
    ListBillingGroupCostReportsRequest,
    ListBillingGroupCostReportsRequestDict,
)
from ..models.list_billing_groups_output import ListBillingGroupsOutput
from ..models.list_billing_groups_request import ListBillingGroupsRequest, ListBillingGroupsRequestDict
from ..models.list_custom_line_item_versions_output import ListCustomLineItemVersionsOutput
from ..models.list_custom_line_item_versions_request import (
    ListCustomLineItemVersionsRequest,
    ListCustomLineItemVersionsRequestDict,
)
from ..models.list_custom_line_items_output import ListCustomLineItemsOutput
from ..models.list_custom_line_items_request import ListCustomLineItemsRequest, ListCustomLineItemsRequestDict
from ..models.list_pricing_plans_associated_with_pricing_rule_output import (
    ListPricingPlansAssociatedWithPricingRuleOutput,
)
from ..models.list_pricing_plans_associated_with_pricing_rule_request import (
    ListPricingPlansAssociatedWithPricingRuleRequest,
    ListPricingPlansAssociatedWithPricingRuleRequestDict,
)
from ..models.list_pricing_plans_output import ListPricingPlansOutput
from ..models.list_pricing_plans_request import ListPricingPlansRequest, ListPricingPlansRequestDict
from ..models.list_pricing_rules_associated_to_pricing_plan_output import ListPricingRulesAssociatedToPricingPlanOutput
from ..models.list_pricing_rules_associated_to_pricing_plan_request import (
    ListPricingRulesAssociatedToPricingPlanRequest,
    ListPricingRulesAssociatedToPricingPlanRequestDict,
)
from ..models.list_pricing_rules_output import ListPricingRulesOutput
from ..models.list_pricing_rules_request import ListPricingRulesRequest, ListPricingRulesRequestDict
from ..models.list_resources_associated_to_custom_line_item_output import ListResourcesAssociatedToCustomLineItemOutput
from ..models.list_resources_associated_to_custom_line_item_request import (
    ListResourcesAssociatedToCustomLineItemRequest,
    ListResourcesAssociatedToCustomLineItemRequestDict,
)
from ..models.list_supplemental_tax_registrations_request import (
    ListSupplementalTaxRegistrationsRequest,
    ListSupplementalTaxRegistrationsRequestDict,
)
from ..models.list_supplemental_tax_registrations_response import ListSupplementalTaxRegistrationsResponse
from ..models.list_tax_exemptions_request import ListTaxExemptionsRequest, ListTaxExemptionsRequestDict
from ..models.list_tax_exemptions_response import ListTaxExemptionsResponse
from ..models.list_tax_registrations_request import ListTaxRegistrationsRequest, ListTaxRegistrationsRequestDict
from ..models.list_tax_registrations_response import ListTaxRegistrationsResponse
from ..models.put_supplemental_tax_registration_request import (
    PutSupplementalTaxRegistrationRequest,
    PutSupplementalTaxRegistrationRequestDict,
)
from ..models.put_supplemental_tax_registration_response import PutSupplementalTaxRegistrationResponse
from ..models.put_tax_exemption_request import PutTaxExemptionRequest, PutTaxExemptionRequestDict
from ..models.put_tax_exemption_response import PutTaxExemptionResponse
from ..models.put_tax_registration_request import PutTaxRegistrationRequest, PutTaxRegistrationRequestDict
from ..models.put_tax_registration_response import PutTaxRegistrationResponse
from ..models.return_savings_plan_request import ReturnSavingsPlanRequest, ReturnSavingsPlanRequestDict
from ..models.return_savings_plan_response import ReturnSavingsPlanResponse
from ..models.tag_resource_request_tag_resource import TagResourceRequestTagResource, TagResourceRequestTagResourceDict
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.untag_resource_request_untag_resource import (
    UntagResourceRequestUntagResource,
    UntagResourceRequestUntagResourceDict,
)
from ..models.update_billing_group_output import UpdateBillingGroupOutput
from ..models.update_billing_group_request import UpdateBillingGroupRequest, UpdateBillingGroupRequestDict
from ..models.update_billing_transfer_preference_output import UpdateBillingTransferPreferenceOutput
from ..models.update_billing_transfer_preference_request import (
    UpdateBillingTransferPreferenceRequest,
    UpdateBillingTransferPreferenceRequestDict,
)
from ..models.update_custom_line_item_output import UpdateCustomLineItemOutput
from ..models.update_custom_line_item_request import UpdateCustomLineItemRequest, UpdateCustomLineItemRequestDict
from ..models.update_pricing_plan_output import UpdatePricingPlanOutput
from ..models.update_pricing_plan_request import UpdatePricingPlanRequest, UpdatePricingPlanRequestDict
from ..models.update_pricing_rule_output import UpdatePricingRuleOutput
from ..models.update_pricing_rule_request import UpdatePricingRuleRequest, UpdatePricingRuleRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_accounts(
        self,
        *,
        body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateAccountsOutput:
        """Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account
        IDs must be a part of the consolidated billing family during the current month, and not already associated with
        another billing group. The maximum number of accounts that can be associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.associate_accounts(body=body, request_options=request_options))

    def associate_pricing_rules(
        self,
        *,
        body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociatePricingRulesOutput:
        """Connects an array of PricingRuleArns to a defined PricingPlan. The maximum number PricingRuleArn that can be
        associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.associate_pricing_rules(body=body, request_options=request_options))

    def batch_associate_resources_to_custom_line_item(
        self,
        *,
        body: (
            BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAssociateResourcesToCustomLineItemOutput:
        """Associates a batch of resources to a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_associate_resources_to_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    def batch_delete_tax_registration(
        self,
        *,
        body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteTaxRegistrationResponse:
        """Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up
        to five accounts in one batch. This API operation can't be used to delete your tax registration in Brazil. Use
        the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.batch_delete_tax_registration(body=body, request_options=request_options))

    def batch_disassociate_resources_from_custom_line_item(
        self,
        *,
        body: (
            BatchDisassociateResourcesFromCustomLineItemRequest
            | BatchDisassociateResourcesFromCustomLineItemRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDisassociateResourcesFromCustomLineItemOutput:
        """Disassociates a batch of resources from a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_disassociate_resources_from_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    def batch_get_invoice_profile(
        self,
        x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under
        the requester management account organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_invoice_profile(x_amz_target, request_options=request_options))

    def batch_get_tax_exemptions(
        self,
        *,
        body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetTaxExemptionsResponse:
        """Get the active tax exemptions for a given list of accounts. The IAM action is tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.batch_get_tax_exemptions(body=body, request_options=request_options))

    def batch_put_tax_registration(
        self,
        *,
        body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutTaxRegistrationResponse:
        """Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax
        registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to
        delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document. Geo

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.batch_put_tax_registration(body=body, request_options=request_options))

    def create_billing_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBillingGroupOutput:
        """Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based
        off of the predefined pricing plan computation.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_billing_group(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_custom_line_item(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomLineItemOutput:
        """Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single
        billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_custom_line_item(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_pricing_plan(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePricingPlanOutput:
        """Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_pricing_plan(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_pricing_rule(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePricingRuleOutput:
        """Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_pricing_rule(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_savings_plan(
        self,
        *,
        body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSavingsPlanResponse:
        """Creates a Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_savings_plan(body=body, request_options=request_options))

    def delete_billing_group(
        self,
        *,
        body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteBillingGroupOutput:
        """Deletes a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_billing_group(body=body, request_options=request_options))

    def delete_custom_line_item(
        self,
        *,
        body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCustomLineItemOutput:
        """Deletes the custom line item identified by the given ARN in the current, or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_custom_line_item(body=body, request_options=request_options))

    def delete_pricing_plan(
        self,
        *,
        body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePricingPlanOutput:
        """Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete
        successfully.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_pricing_plan(body=body, request_options=request_options))

    def delete_pricing_rule(
        self,
        *,
        body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeletePricingRuleOutput:
        """Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_pricing_rule(body=body, request_options=request_options))

    def delete_queued_savings_plan(
        self,
        *,
        body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the queued purchase for the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_queued_savings_plan(body=body, request_options=request_options))

    def delete_supplemental_tax_registration(
        self,
        *,
        body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_supplemental_tax_registration(body=body, request_options=request_options)
        )

    def delete_tax_registration(
        self,
        *,
        body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes tax registration for a single account. This API operation can't be used to delete your tax
        registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_tax_registration(body=body, request_options=request_options))

    def describe_budget_action_histories(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a budget action history detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_budget_action_histories(x_amz_target, request_options=request_options)
        )

    def describe_budget_notifications_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the budget names and notifications that are associated with an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_budget_notifications_for_account(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_budget_performance_history(
        self,
        x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the history for DAILY, MONTHLY, and QUARTERLY budgets. Budget history isn't available for ANNUAL
        budgets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ExpiredNextTokenException;
                InvalidNextTokenException; InvalidParameterException; ThrottlingException InternalErrorException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_budget_performance_history(x_amz_target, request_options=request_options)
        )

    def describe_savings_plan_rates(
        self,
        *,
        body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlanRatesResponse:
        """Describes the rates for a specific, existing Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SavingsplansValidationException | SavingsplansResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_savings_plan_rates(body=body, request_options=request_options))

    def describe_savings_plans(
        self,
        *,
        body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansResponse:
        """Describes the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_savings_plans(body=body, request_options=request_options))

    def describe_savings_plans_offering_rates(
        self,
        *,
        body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansOfferingRatesResponse:
        """Describes the offering rates for Savings Plans you might want to purchase.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_savings_plans_offering_rates(body=body, request_options=request_options)
        )

    def describe_savings_plans_offerings(
        self,
        *,
        body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansOfferingsResponse:
        """Describes the offerings for the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_savings_plans_offerings(body=body, request_options=request_options)
        )

    def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata for one service or a list of the metadata for all services. Use this without a service
        code to get the service codes for all services. Use it with a service code, such as AmazonEC2, to get
        information specific to that service, such as the attribute names available for that service. For example, some
        of the attribute names available for EC2 are volumeType, maxIopsVolume, operation, locationType, and
        instanceCapacity10xlarge.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_services(x_amz_target, request_options=request_options))

    def disassociate_accounts(
        self,
        *,
        body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateAccountsOutput:
        """Removes the specified list of account IDs from the given billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_accounts(body=body, request_options=request_options))

    def disassociate_pricing_rules(
        self,
        *,
        body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociatePricingRulesOutput:
        """Disassociates a list of pricing rules from a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_pricing_rules(body=body, request_options=request_options))

    def get_account_activity(
        self, x_amz_target: XAmzTargetGetAccountActivityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a specific activity record that is available to the customer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_activity(x_amz_target, request_options=request_options))

    def get_account_plan_state(
        self, x_amz_target: XAmzTargetGetAccountPlanStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This returns all of the information related to the state of the account plan related to Free Tier.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_plan_state(x_amz_target, request_options=request_options))

    def get_approximate_usage_records(
        self,
        x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_approximate_usage_records(x_amz_target, request_options=request_options)
        )

    def get_attribute_values(
        self, x_amz_target: XAmzTargetGetAttributeValuesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For
        a list of available attributes, see Offer File Definitions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_attribute_values(x_amz_target, request_options=request_options))

    def get_billing_group_cost_report(
        self,
        *,
        body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBillingGroupCostReportOutput:
        """Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro
        forma cost) by Amazon Web Services service for a specific billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_billing_group_cost_report(body=body, request_options=request_options))

    def get_billing_preferences(
        self, x_amz_target: XAmzTargetGetBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability:
        which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical
        record of sharing changes, and per-credit options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_billing_preferences(x_amz_target, request_options=request_options))

    def get_billing_transfer_preference(
        self,
        *,
        body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBillingTransferPreferenceOutput:
        """Retrieves the auto billing group creation preference for a billing transfer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_billing_transfer_preference(body=body, request_options=request_options)
        )

    def get_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a commitment purchase analysis result based on the AnalysisId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AnalysisNotFoundException; DataUnavailableException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_commitment_purchase_analysis(x_amz_target, request_options=request_options)
        )

    def get_contract_information(
        self,
        x_amz_target: XAmzTargetGetContractInformationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific private pricing contract, including its term (duration), eligible payer
        accounts, investment accounts, and legal entities. This operation is read-only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contract_information(x_amz_target, request_options=request_options))

    def get_cost_and_usage_comparisons(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you
        have enabled multi-year data at monthly granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; InvalidNextTokenException;
                LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_cost_and_usage_comparisons(x_amz_target, request_options=request_options)
        )

    def get_cost_comparison_drivers(
        self,
        x_amz_target: XAmzTargetGetCostComparisonDriversOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage
        changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly
        granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; InvalidNextTokenException;
                LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_cost_comparison_drivers(x_amz_target, request_options=request_options)
        )

    def get_credit_allocation_history(
        self,
        x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's
        bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports
        pagination and optional filtering to a single credit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_credit_allocation_history(x_amz_target, request_options=request_options)
        )

    def get_credits(
        self, x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its
        identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled
        status. When the caller is the management account of a consolidated billing family and payerAccountFlag is true,
        the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by
        the account specified in accountId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_credits(x_amz_target, request_options=request_options))

    def get_enterprise_support_charge_summary(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support
        profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_enterprise_support_charge_summary(x_amz_target, request_options=request_options)
        )

    def get_enterprise_support_contract_details(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Enterprise Support contract details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_enterprise_support_contract_details(
                x_amz_target, request_options=request_options
            ),
        )

    def get_execution(
        self, x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Exports data based on the source data update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_execution(x_amz_target, request_options=request_options))

    def get_free_tier_usage(
        self, x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all Free Tier usage objects that match your filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_free_tier_usage(x_amz_target, request_options=request_options))

    def get_invoice_pdf(
        self, x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a URL to download the invoice document and supplemental documents associated with an invoice. The
        URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated
        invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated
        invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the
        invoicing:GetInvoicePDF policy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_invoice_pdf(x_amz_target, request_options=request_options))

    def get_preferences(
        self, x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented—estimated savings after
        discounts or estimated savings before discounts, for example.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_preferences(x_amz_target, request_options=request_options))

    def get_price_list_file_url(
        self, x_amz_target: XAmzTargetGetPriceListFileUrlOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns the URL that you can retrieve your Price List file from. This URL is based on the PriceListArn and
        FileFormat that you retrieve from the ListPriceLists response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; NotFoundException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_price_list_file_url(x_amz_target, request_options=request_options))

    def get_products(
        self, x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all products that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_products(x_amz_target, request_options=request_options))

    def get_reservation_coverage(
        self,
        x_amz_target: XAmzTargetGetReservationCoverageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic
        Compute Cloud, Amazon ElastiCache, Amazon Relational Database Service, or Amazon Redshift usage is covered by a
        reservation. An organization's management account can see the coverage of the associated member accounts. This
        supports dimensions, cost categories, and nested expressions. For any time period, you can filter data about
        reservation usage by the following dimensions: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION INSTANCE_TYPE
        LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION SERVICE TAG TENANCY To determine valid values for a dimension,
        use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_reservation_coverage(x_amz_target, request_options=request_options))

    def get_reservation_utilization(
        self,
        x_amz_target: XAmzTargetGetReservationUtilizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the reservation utilization for your account. Management account in an organization have access to
        member accounts. You can filter data by dimensions in a time period. You can use GetDimensionValues to determine
        the possible dimension values. Currently, you can group only by SUBSCRIPTION_ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_reservation_utilization(x_amz_target, request_options=request_options)
        )

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the resource-based policy document attached to the resource in JSON format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    def get_savings_plan_purchase_recommendation_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that
        construct the cost, coverage, and utilization charts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_savings_plan_purchase_recommendation_details(
                x_amz_target, request_options=request_options
            ),
        )

    def get_savings_plans_coverage(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is
        covered by a Savings Plan. An organization’s management account can see the coverage of the associated member
        accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter
        data for Savings Plans usage with the following dimensions: LINKED_ACCOUNT REGION SERVICE INSTANCE_FAMILY To
        determine valid values for a dimension, use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_savings_plans_coverage(x_amz_target, request_options=request_options))

    def get_savings_plans_utilization(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly
        granularity. Management account in an organization have access to member accounts. You can use
        GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. You can't group by any dimension
        values for GetSavingsPlansUtilization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_savings_plans_utilization(x_amz_target, request_options=request_options)
        )

    def get_savings_plans_utilization_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves attribute data along with aggregate utilization and savings data for a given time period. This
        doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a
        single response similar to GetSavingsPlanUtilization, but you have the option to make multiple calls to
        GetSavingsPlanUtilizationDetails by providing individual dates. You can use GetDimensionValues in SAVINGS_PLANS
        to determine the possible dimension values. GetSavingsPlanUtilizationDetails internally groups data by
        SavingsPlansArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_savings_plans_utilization_details(x_amz_target, request_options=request_options)
        )

    def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata for the specified table and table properties. This includes the list of columns in the
        table schema, their data types, and column descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_table(x_amz_target, request_options=request_options))

    def get_tax_exemption_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTaxExemptionTypesResponse:
        """Get supported tax exemption types. The IAM action is tax:GetExemptions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_tax_exemption_types(request_options=request_options))

    def get_tax_inheritance(self, *, request_options: RequestOptionsOrDict | None = None) -> GetTaxInheritanceResponse:
        """The get account tax inheritance status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_tax_inheritance(request_options=request_options))

    def get_tax_registration(
        self,
        *,
        body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTaxRegistrationResponse:
        """Retrieves tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_tax_registration(body=body, request_options=request_options))

    def get_tax_registration_document(
        self,
        *,
        body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTaxRegistrationDocumentResponse:
        """Downloads your tax documents to the Amazon S3 bucket that you specify in your request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``TaxValidationException |
                TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_tax_registration_document(body=body, request_options=request_options))

    def list_account_activities(
        self, x_amz_target: XAmzTargetListAccountActivitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of activities that are available. This operation supports pagination and filtering by status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_account_activities(x_amz_target, request_options=request_options))

    def list_account_associations(
        self,
        *,
        body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountAssociationsOutput:
        """This is a paginated call to list linked accounts that are linked to the payer account for the specified time
        period. If no information is provided, the current billing period is used. The response will optionally include
        the billing group that's associated with the linked account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_account_associations(body=body, request_options=request_options))

    def list_bill_estimate_commitments(
        self,
        x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitments associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_bill_estimate_commitments(x_amz_target, request_options=request_options)
        )

    def list_bill_estimate_input_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the input commitment modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_bill_estimate_input_commitment_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    def list_bill_estimate_input_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the input usage modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_bill_estimate_input_usage_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    def list_bill_estimate_line_items(
        self,
        x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the line items associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_bill_estimate_line_items(x_amz_target, request_options=request_options)
        )

    def list_billing_group_cost_reports(
        self,
        *,
        body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBillingGroupCostReportsOutput:
        """A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon
        Web Services charges based on the associated pricing plan of a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_billing_group_cost_reports(body=body, request_options=request_options)
        )

    def list_billing_groups(
        self,
        *,
        body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBillingGroupsOutput:
        """A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a
        billing group, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_billing_groups(body=body, request_options=request_options))

    def list_billing_view_segments(
        self,
        x_amz_target: XAmzTargetListBillingViewSegmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the segments of a billing view over a given time period. Each segment identifies the billing domain
        (PRO_FORMA or BILLABLE) and the account relationships that apply during its time range. If you don't provide an
        arn, the response includes segments for the caller's PRIMARY billing view. If a mid-period change occurs, the
        response includes multiple segments, each with its own time range. The response omits hidden segments, so the
        segments it returns might not cover the entire requested time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_billing_view_segments(x_amz_target, request_options=request_options))

    def list_business_support_account_charges(
        self,
        x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Business Support charges broken down at the linked account level for a given billing month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_business_support_account_charges(x_amz_target, request_options=request_options)
        )

    def list_business_support_subscription_history(
        self,
        x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the history of Business Support subscription contracts across accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_business_support_subscription_history(
                x_amz_target, request_options=request_options
            ),
        )

    def list_commitment_purchase_analyses(
        self,
        x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitment purchase analyses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_commitment_purchase_analyses(x_amz_target, request_options=request_options)
        )

    def list_contractual_investment_summaries(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investment summaries within a specific private pricing contract. This operation is read-only and
        paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_contractual_investment_summaries(x_amz_target, request_options=request_options)
        )

    def list_contractual_investments(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investments within a specific investment summary. This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_contractual_investments(x_amz_target, request_options=request_options)
        )

    def list_cost_allocation_tag_backfill_history(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of your historical cost allocation tag backfill requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_cost_allocation_tag_backfill_history(
                x_amz_target, request_options=request_options
            ),
        )

    def list_cost_category_resource_associations(
        self,
        x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns resource associations of all cost categories defined in the account. You have the option to use
        CostCategoryArn to get the association for a specific cost category. ListCostCategoryResourceAssociations
        supports pagination. The request can have a MaxResults range up to 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_cost_category_resource_associations(
                x_amz_target, request_options=request_options
            ),
        )

    def list_custom_line_item_versions(
        self,
        *,
        body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomLineItemVersionsOutput:
        """A paginated call to get a list of all custom line item versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_line_item_versions(body=body, request_options=request_options)
        )

    def list_custom_line_items(
        self,
        *,
        body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomLineItemsOutput:
        """A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't
        provide a billing period, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_custom_line_items(body=body, request_options=request_options))

    def list_efficiency_metrics(
        self, x_amz_target: XAmzTargetListEfficiencyMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The
        metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and
        measures how effectively you're optimizing your Cloud resources. The operation supports both daily and monthly
        time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned
        as time-series data, enabling you to analyze trends in your cost optimization performance over the specified
        time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_efficiency_metrics(x_amz_target, request_options=request_options))

    def list_enrollment_statuses(
        self,
        x_amz_target: XAmzTargetListEnrollmentStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled
        under the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_enrollment_statuses(x_amz_target, request_options=request_options))

    def list_enterprise_support_linked_account_charges(
        self,
        x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Support-eligible spend broken down at linked account level.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_enterprise_support_linked_account_charges(
                x_amz_target, request_options=request_options
            ),
        )

    def list_executions(
        self, x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the historical executions for the export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_executions(x_amz_target, request_options=request_options))

    def list_invoice_summaries(
        self, x_amz_target: XAmzTargetListInvoiceSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves your invoice details programmatically, without line item details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_invoice_summaries(x_amz_target, request_options=request_options))

    def list_price_lists(
        self, x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns a list of Price List references that the requester if authorized to view, given a ServiceCode,
        CurrencyCode, and an EffectiveDate. Use without a RegionCode filter to list Price List references from all
        available Amazon Web Services Regions. Use with a RegionCode filter to get the Price List reference that's
        specific to a specific Amazon Web Services Region. You can use the PriceListArn from the response to get your
        preferred Price List files through the GetPriceListFileUrl API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_price_lists(x_amz_target, request_options=request_options))

    def list_pricing_plans(
        self,
        *,
        body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPricingPlansOutput:
        """A paginated call to get pricing plans for the given billing period. If you don't provide a billing period,
        the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_pricing_plans(body=body, request_options=request_options))

    def list_pricing_plans_associated_with_pricing_rule(
        self,
        *,
        body: (
            ListPricingPlansAssociatedWithPricingRuleRequest
            | ListPricingPlansAssociatedWithPricingRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPricingPlansAssociatedWithPricingRuleOutput:
        """A list of the pricing plans that are associated with a pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pricing_plans_associated_with_pricing_rule(
                body=body, request_options=request_options
            ),
        )

    def list_pricing_rules(
        self,
        *,
        body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPricingRulesOutput:
        """Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_pricing_rules(body=body, request_options=request_options))

    def list_pricing_rules_associated_to_pricing_plan(
        self,
        *,
        body: (
            ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPricingRulesAssociatedToPricingPlanOutput:
        """Lists the pricing rules that are associated with a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pricing_rules_associated_to_pricing_plan(
                body=body, request_options=request_options
            ),
        )

    def list_procurement_portal_suppliers(
        self,
        x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the suppliers configured for a specified procurement portal, including supplier identifiers and
        associated metadata. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_procurement_portal_suppliers(x_amz_target, request_options=request_options)
        )

    def list_procurement_portals(
        self,
        x_amz_target: XAmzTargetListProcurementPortalsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order
        retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the
        supported document and attachment types. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_procurement_portals(x_amz_target, request_options=request_options))

    def list_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendationSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a concise representation of savings estimates for resources. Also returns de-duped savings across
        different types of recommendations. The following filters are not supported for this API: recommendationIds,
        resourceArns, and resourceIds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_recommendation_summaries(x_amz_target, request_options=request_options)
        )

    def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of recommended actions that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_recommended_actions(x_amz_target, request_options=request_options))

    def list_resources_associated_to_custom_line_item(
        self,
        *,
        body: (
            ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListResourcesAssociatedToCustomLineItemOutput:
        """List the resources that are associated to a custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_resources_associated_to_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    def list_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of your historical recommendation generations within the past 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_savings_plans_purchase_recommendation_generation(
                x_amz_target, request_options=request_options
            ),
        )

    def list_supplemental_tax_registrations(
        self,
        *,
        body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSupplementalTaxRegistrationsResponse:
        """Retrieves supplemental tax registrations for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_supplemental_tax_registrations(body=body, request_options=request_options)
        )

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all available tables in data exports.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    def list_tax_exemptions(
        self,
        *,
        body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTaxExemptionsResponse:
        """Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is
        tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tax_exemptions(body=body, request_options=request_options))

    def list_tax_registrations(
        self,
        *,
        body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTaxRegistrationsResponse:
        """Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to
        retrieve up to 100 accounts' tax registrations in one call (default 50).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tax_registrations(body=body, request_options=request_options))

    def provide_anomaly_feedback(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the feedback property of a given cost anomaly.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.provide_anomaly_feedback(x_amz_target, request_options=request_options))

    def put_supplemental_tax_registration(
        self,
        *,
        body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutSupplementalTaxRegistrationResponse:
        """Stores supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_supplemental_tax_registration(body=body, request_options=request_options)
        )

    def put_tax_exemption(
        self,
        *,
        body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutTaxExemptionResponse:
        """Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM
        action is tax:UpdateExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AttachmentUploadException; ValidationException
                CaseCreationLimitExceededException InternalServerException ResourceNotFoundException ``error`` is
                ``AttachmentUploadException | AccessDeniedException | TaxResourceNotFoundException |
                CaseCreationLimitExceededException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_tax_exemption(body=body, request_options=request_options))

    def put_tax_inheritance(
        self,
        *,
        body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The updated tax inheritance status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_tax_inheritance(body=body, request_options=request_options))

    def put_tax_registration(
        self,
        *,
        body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutTaxRegistrationResponse:
        """Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll
        need to delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document.
        Georgia The valid personType values are Physical Person and Business. Indonesia PutTaxRegistration: The

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_tax_registration(body=body, request_options=request_options))

    def redeem_credits(
        self, x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new
        credit is added to the account's credit ledger with the amount, validity period, and applicable products defined
        by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit
        application order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.redeem_credits(x_amz_target, request_options=request_options))

    def return_savings_plan(
        self,
        *,
        body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReturnSavingsPlanResponse:
        """Returns the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.return_savings_plan(body=body, request_options=request_options))

    def send_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Sends a validation request for a procurement portal preference. This
        operation initiates the validation process by issuing a validation code that confirms ownership and connectivity
        of the configured procurement portal endpoint. Use VerifyProcurementPortalValidation to submit the received code
        and complete validation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.send_procurement_portal_validation(x_amz_target, request_options=request_options)
        )

    def start_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This
        enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; GenerationExistsException; LimitExceededException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_commitment_purchase_analysis(x_amz_target, request_options=request_options)
        )

    def start_cost_allocation_tag_backfill(
        self,
        x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Request a cost allocation tag backfill. This will backfill the activation status (either active or inactive)
        for all tag keys from para:BackfillFrom up to the time this request is made. You can request a backfill once
        every 24 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackfillLimitExceededException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_cost_allocation_tag_backfill(x_amz_target, request_options=request_options)
        )

    def start_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings
        Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You
        can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.
        StartSavingsPlansPurchaseRecommendationGeneration has no request syntax because no input parameters are needed
        to support this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; GenerationExistsException; LimitExceededException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_savings_plans_purchase_recommendation_generation(
                x_amz_target, request_options=request_options
            ),
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def tag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """An API operation for adding one or more tags (key-value pairs) to a resource. You can use the TagResource
        operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is
        appended to the list of tags associated with the resource. If you specify a tag key that is already associated
        with the resource, the new tag value you specify replaces the previous value for that tag. Although the maximum
        number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException; TooManyTagsException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_aws_cost_explorer_service_operations_api(
                x_amz_target, request_options=request_options
            ),
        )

    def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the specified tags to the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
                body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    def untag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_aws_cost_explorer_service_operations_api(
                x_amz_target, request_options=request_options
            ),
        )

    def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SavingsplansValidationException | SavingsplansResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
                body=body, request_options=request_options
            ),
        )

    def update_billing_group(
        self,
        *,
        body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBillingGroupOutput:
        """This updates an existing billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_billing_group(body=body, request_options=request_options))

    def update_billing_preferences(
        self,
        x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and
        has its own set of supported keys. The action sets the value for each provided key; keys not present in the
        request are unchanged. Sharing keys (RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING, and sharing keys under
        CREDIT_PREFERENCE_OPTIONS) may only be set by the management account of a consolidated billing family. The
        credit/{creditId}/status key may be set by member accounts for credits they own, or by the management account
        for any credit in the family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_billing_preferences(x_amz_target, request_options=request_options))

    def update_billing_transfer_preference(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBillingTransferPreferenceOutput:
        """Sets the auto billing group creation preference for a billing transfer. When the preference is enabled,
        Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the
        pricing plan that you specify, for each account that transfers its bill to the bill source account of this
        billing transfer. The preference applies only to billing groups that are created after you enable it. Enabling
        the preference requires the iam:CreateServiceLinkedRole permission. While a pricing plan is specified in an
        enabled preference, you can't delete that pricing plan.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_billing_transfer_preference(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def update_cost_allocation_tags_status(
        self,
        x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's
        updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't have any effect on
        the tag status (for example, activating the active tag).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_cost_allocation_tags_status(x_amz_target, request_options=request_options)
        )

    def update_custom_line_item(
        self,
        *,
        body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCustomLineItemOutput:
        """Update an existing custom line item in the current or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_custom_line_item(body=body, request_options=request_options))

    def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its
        recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your
        account to access its data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_enrollment_status(x_amz_target, request_options=request_options))

    def update_preferences(
        self, x_amz_target: XAmzTargetUpdatePreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_preferences(x_amz_target, request_options=request_options))

    def update_pricing_plan(
        self,
        *,
        body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePricingPlanOutput:
        """This updates an existing pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_pricing_plan(body=body, request_options=request_options))

    def update_pricing_rule(
        self,
        *,
        body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePricingRuleOutput:
        """Updates an existing pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_pricing_rule(body=body, request_options=request_options))

    def update_procurement_portal_preference_status(
        self,
        x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates the status of a procurement portal preference, including the
        activation state of e-invoice delivery and purchase order retrieval features.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_procurement_portal_preference_status(
                x_amz_target, request_options=request_options
            ),
        )

    def upgrade_account_plan(
        self, x_amz_target: XAmzTargetUpgradeAccountPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The account plan type for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upgrade_account_plan(x_amz_target, request_options=request_options))

    def verify_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Submits a validation code to complete the validation of a procurement portal
        preference. Use this operation after calling SendProcurementPortalValidation to confirm ownership and
        connectivity of the configured procurement portal endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.verify_procurement_portal_validation(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_accounts(
        self,
        *,
        body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateAccountsOutput:
        """Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account
        IDs must be a part of the consolidated billing family during the current month, and not already associated with
        another billing group. The maximum number of accounts that can be associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.associate_accounts(body=body, request_options=request_options))

    async def associate_pricing_rules(
        self,
        *,
        body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociatePricingRulesOutput:
        """Connects an array of PricingRuleArns to a defined PricingPlan. The maximum number PricingRuleArn that can be
        associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.associate_pricing_rules(body=body, request_options=request_options))

    async def batch_associate_resources_to_custom_line_item(
        self,
        *,
        body: (
            BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAssociateResourcesToCustomLineItemOutput:
        """Associates a batch of resources to a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_associate_resources_to_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    async def batch_delete_tax_registration(
        self,
        *,
        body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteTaxRegistrationResponse:
        """Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up
        to five accounts in one batch. This API operation can't be used to delete your tax registration in Brazil. Use
        the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_tax_registration(body=body, request_options=request_options)
        )

    async def batch_disassociate_resources_from_custom_line_item(
        self,
        *,
        body: (
            BatchDisassociateResourcesFromCustomLineItemRequest
            | BatchDisassociateResourcesFromCustomLineItemRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDisassociateResourcesFromCustomLineItemOutput:
        """Disassociates a batch of resources from a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_disassociate_resources_from_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    async def batch_get_invoice_profile(
        self,
        x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under
        the requester management account organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_invoice_profile(x_amz_target, request_options=request_options)
        )

    async def batch_get_tax_exemptions(
        self,
        *,
        body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetTaxExemptionsResponse:
        """Get the active tax exemptions for a given list of accounts. The IAM action is tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_tax_exemptions(body=body, request_options=request_options)
        )

    async def batch_put_tax_registration(
        self,
        *,
        body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutTaxRegistrationResponse:
        """Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax
        registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to
        delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document. Geo

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_put_tax_registration(body=body, request_options=request_options)
        )

    async def create_billing_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBillingGroupOutput:
        """Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based
        off of the predefined pricing plan computation.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_billing_group(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_custom_line_item(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomLineItemOutput:
        """Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single
        billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_line_item(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_pricing_plan(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePricingPlanOutput:
        """Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceLimitExceededException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | ServiceLimitExceededException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_pricing_plan(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_pricing_rule(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePricingRuleOutput:
        """Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceLimitExceededException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                ServiceLimitExceededException | BillingconductorAccessDeniedException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_pricing_rule(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_savings_plan(
        self,
        *,
        body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSavingsPlanResponse:
        """Creates a Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_savings_plan(body=body, request_options=request_options))

    async def delete_billing_group(
        self,
        *,
        body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteBillingGroupOutput:
        """Deletes a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_billing_group(body=body, request_options=request_options))

    async def delete_custom_line_item(
        self,
        *,
        body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCustomLineItemOutput:
        """Deletes the custom line item identified by the given ARN in the current, or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_custom_line_item(body=body, request_options=request_options))

    async def delete_pricing_plan(
        self,
        *,
        body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePricingPlanOutput:
        """Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete
        successfully.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_pricing_plan(body=body, request_options=request_options))

    async def delete_pricing_rule(
        self,
        *,
        body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeletePricingRuleOutput:
        """Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorConflictException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_pricing_rule(body=body, request_options=request_options))

    async def delete_queued_savings_plan(
        self,
        *,
        body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the queued purchase for the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_queued_savings_plan(body=body, request_options=request_options)
        )

    async def delete_supplemental_tax_registration(
        self,
        *,
        body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_supplemental_tax_registration(
                body=body, request_options=request_options
            ),
        )

    async def delete_tax_registration(
        self,
        *,
        body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes tax registration for a single account. This API operation can't be used to delete your tax
        registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_tax_registration(body=body, request_options=request_options))

    async def describe_budget_action_histories(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a budget action history detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_action_histories(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_budget_notifications_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the budget names and notifications that are associated with an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_notifications_for_account(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_budget_performance_history(
        self,
        x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the history for DAILY, MONTHLY, and QUARTERLY budgets. Budget history isn't available for ANNUAL
        budgets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ExpiredNextTokenException;
                InvalidNextTokenException; InvalidParameterException; ThrottlingException InternalErrorException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_performance_history(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_savings_plan_rates(
        self,
        *,
        body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlanRatesResponse:
        """Describes the rates for a specific, existing Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SavingsplansValidationException | SavingsplansResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_savings_plan_rates(body=body, request_options=request_options)
        )

    async def describe_savings_plans(
        self,
        *,
        body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansResponse:
        """Describes the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_savings_plans(body=body, request_options=request_options))

    async def describe_savings_plans_offering_rates(
        self,
        *,
        body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansOfferingRatesResponse:
        """Describes the offering rates for Savings Plans you might want to purchase.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_savings_plans_offering_rates(
                body=body, request_options=request_options
            ),
        )

    async def describe_savings_plans_offerings(
        self,
        *,
        body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeSavingsPlansOfferingsResponse:
        """Describes the offerings for the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``SavingsplansValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_savings_plans_offerings(body=body, request_options=request_options)
        )

    async def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata for one service or a list of the metadata for all services. Use this without a service
        code to get the service codes for all services. Use it with a service code, such as AmazonEC2, to get
        information specific to that service, such as the attribute names available for that service. For example, some
        of the attribute names available for EC2 are volumeType, maxIopsVolume, operation, locationType, and
        instanceCapacity10xlarge.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_services(x_amz_target, request_options=request_options))

    async def disassociate_accounts(
        self,
        *,
        body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateAccountsOutput:
        """Removes the specified list of account IDs from the given billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.disassociate_accounts(body=body, request_options=request_options))

    async def disassociate_pricing_rules(
        self,
        *,
        body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociatePricingRulesOutput:
        """Disassociates a list of pricing rules from a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_pricing_rules(body=body, request_options=request_options)
        )

    async def get_account_activity(
        self,
        x_amz_target: XAmzTargetGetAccountActivityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a specific activity record that is available to the customer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_activity(x_amz_target, request_options=request_options))

    async def get_account_plan_state(
        self,
        x_amz_target: XAmzTargetGetAccountPlanStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This returns all of the information related to the state of the account plan related to Free Tier.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_account_plan_state(x_amz_target, request_options=request_options)
        )

    async def get_approximate_usage_records(
        self,
        x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_approximate_usage_records(x_amz_target, request_options=request_options)
        )

    async def get_attribute_values(
        self,
        x_amz_target: XAmzTargetGetAttributeValuesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For
        a list of available attributes, see Offer File Definitions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_attribute_values(x_amz_target, request_options=request_options))

    async def get_billing_group_cost_report(
        self,
        *,
        body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBillingGroupCostReportOutput:
        """Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro
        forma cost) by Amazon Web Services service for a specific billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_billing_group_cost_report(body=body, request_options=request_options)
        )

    async def get_billing_preferences(
        self,
        x_amz_target: XAmzTargetGetBillingPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability:
        which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical
        record of sharing changes, and per-credit options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_billing_preferences(x_amz_target, request_options=request_options)
        )

    async def get_billing_transfer_preference(
        self,
        *,
        body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBillingTransferPreferenceOutput:
        """Retrieves the auto billing group creation preference for a billing transfer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_billing_transfer_preference(body=body, request_options=request_options)
        )

    async def get_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a commitment purchase analysis result based on the AnalysisId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AnalysisNotFoundException; DataUnavailableException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_commitment_purchase_analysis(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_contract_information(
        self,
        x_amz_target: XAmzTargetGetContractInformationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specific private pricing contract, including its term (duration), eligible payer
        accounts, investment accounts, and legal entities. This operation is read-only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_contract_information(x_amz_target, request_options=request_options)
        )

    async def get_cost_and_usage_comparisons(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you
        have enabled multi-year data at monthly granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; InvalidNextTokenException;
                LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_cost_and_usage_comparisons(x_amz_target, request_options=request_options)
        )

    async def get_cost_comparison_drivers(
        self,
        x_amz_target: XAmzTargetGetCostComparisonDriversOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage
        changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly
        granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; InvalidNextTokenException;
                LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_cost_comparison_drivers(x_amz_target, request_options=request_options)
        )

    async def get_credit_allocation_history(
        self,
        x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's
        bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports
        pagination and optional filtering to a single credit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_credit_allocation_history(x_amz_target, request_options=request_options)
        )

    async def get_credits(
        self, x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its
        identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled
        status. When the caller is the management account of a consolidated billing family and payerAccountFlag is true,
        the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by
        the account specified in accountId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_credits(x_amz_target, request_options=request_options))

    async def get_enterprise_support_charge_summary(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support
        profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_enterprise_support_charge_summary(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_enterprise_support_contract_details(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Enterprise Support contract details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_enterprise_support_contract_details(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_execution(
        self, x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Exports data based on the source data update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_execution(x_amz_target, request_options=request_options))

    async def get_free_tier_usage(
        self, x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all Free Tier usage objects that match your filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_free_tier_usage(x_amz_target, request_options=request_options))

    async def get_invoice_pdf(
        self, x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a URL to download the invoice document and supplemental documents associated with an invoice. The
        URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated
        invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated
        invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the
        invoicing:GetInvoicePDF policy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_invoice_pdf(x_amz_target, request_options=request_options))

    async def get_preferences(
        self, x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented—estimated savings after
        discounts or estimated savings before discounts, for example.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_preferences(x_amz_target, request_options=request_options))

    async def get_price_list_file_url(
        self,
        x_amz_target: XAmzTargetGetPriceListFileUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns the URL that you can retrieve your Price List file from. This URL is based on the PriceListArn and
        FileFormat that you retrieve from the ListPriceLists response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; NotFoundException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_price_list_file_url(x_amz_target, request_options=request_options)
        )

    async def get_products(
        self, x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all products that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_products(x_amz_target, request_options=request_options))

    async def get_reservation_coverage(
        self,
        x_amz_target: XAmzTargetGetReservationCoverageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic
        Compute Cloud, Amazon ElastiCache, Amazon Relational Database Service, or Amazon Redshift usage is covered by a
        reservation. An organization's management account can see the coverage of the associated member accounts. This
        supports dimensions, cost categories, and nested expressions. For any time period, you can filter data about
        reservation usage by the following dimensions: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION INSTANCE_TYPE
        LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION SERVICE TAG TENANCY To determine valid values for a dimension,
        use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_reservation_coverage(x_amz_target, request_options=request_options)
        )

    async def get_reservation_utilization(
        self,
        x_amz_target: XAmzTargetGetReservationUtilizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the reservation utilization for your account. Management account in an organization have access to
        member accounts. You can filter data by dimensions in a time period. You can use GetDimensionValues to determine
        the possible dimension values. Currently, you can group only by SUBSCRIPTION_ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_reservation_utilization(x_amz_target, request_options=request_options)
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource-based policy document attached to the resource in JSON format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(x_amz_target, request_options=request_options))

    async def get_savings_plan_purchase_recommendation_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that
        construct the cost, coverage, and utilization charts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_savings_plan_purchase_recommendation_details(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_savings_plans_coverage(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is
        covered by a Savings Plan. An organization’s management account can see the coverage of the associated member
        accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter
        data for Savings Plans usage with the following dimensions: LINKED_ACCOUNT REGION SERVICE INSTANCE_FAMILY To
        determine valid values for a dimension, use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_savings_plans_coverage(x_amz_target, request_options=request_options)
        )

    async def get_savings_plans_utilization(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly
        granularity. Management account in an organization have access to member accounts. You can use
        GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. You can't group by any dimension
        values for GetSavingsPlansUtilization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_savings_plans_utilization(x_amz_target, request_options=request_options)
        )

    async def get_savings_plans_utilization_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves attribute data along with aggregate utilization and savings data for a given time period. This
        doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a
        single response similar to GetSavingsPlanUtilization, but you have the option to make multiple calls to
        GetSavingsPlanUtilizationDetails by providing individual dates. You can use GetDimensionValues in SAVINGS_PLANS
        to determine the possible dimension values. GetSavingsPlanUtilizationDetails internally groups data by
        SavingsPlansArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_savings_plans_utilization_details(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata for the specified table and table properties. This includes the list of columns in the
        table schema, their data types, and column descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_table(x_amz_target, request_options=request_options))

    async def get_tax_exemption_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTaxExemptionTypesResponse:
        """Get supported tax exemption types. The IAM action is tax:GetExemptions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_tax_exemption_types(request_options=request_options))

    async def get_tax_inheritance(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTaxInheritanceResponse:
        """The get account tax inheritance status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_tax_inheritance(request_options=request_options))

    async def get_tax_registration(
        self,
        *,
        body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTaxRegistrationResponse:
        """Retrieves tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_tax_registration(body=body, request_options=request_options))

    async def get_tax_registration_document(
        self,
        *,
        body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTaxRegistrationDocumentResponse:
        """Downloads your tax documents to the Amazon S3 bucket that you specify in your request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``TaxValidationException |
                TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_tax_registration_document(body=body, request_options=request_options)
        )

    async def list_account_activities(
        self,
        x_amz_target: XAmzTargetListAccountActivitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of activities that are available. This operation supports pagination and filtering by status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_account_activities(x_amz_target, request_options=request_options)
        )

    async def list_account_associations(
        self,
        *,
        body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountAssociationsOutput:
        """This is a paginated call to list linked accounts that are linked to the payer account for the specified time
        period. If no information is provided, the current billing period is used. The response will optionally include
        the billing group that's associated with the linked account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_account_associations(body=body, request_options=request_options)
        )

    async def list_bill_estimate_commitments(
        self,
        x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitments associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_bill_estimate_commitments(x_amz_target, request_options=request_options)
        )

    async def list_bill_estimate_input_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the input commitment modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_bill_estimate_input_commitment_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_bill_estimate_input_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the input usage modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_bill_estimate_input_usage_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_bill_estimate_line_items(
        self,
        x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the line items associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_bill_estimate_line_items(x_amz_target, request_options=request_options)
        )

    async def list_billing_group_cost_reports(
        self,
        *,
        body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBillingGroupCostReportsOutput:
        """A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon
        Web Services charges based on the associated pricing plan of a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_billing_group_cost_reports(body=body, request_options=request_options)
        )

    async def list_billing_groups(
        self,
        *,
        body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBillingGroupsOutput:
        """A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a
        billing group, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_billing_groups(body=body, request_options=request_options))

    async def list_billing_view_segments(
        self,
        x_amz_target: XAmzTargetListBillingViewSegmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the segments of a billing view over a given time period. Each segment identifies the billing domain
        (PRO_FORMA or BILLABLE) and the account relationships that apply during its time range. If you don't provide an
        arn, the response includes segments for the caller's PRIMARY billing view. If a mid-period change occurs, the
        response includes multiple segments, each with its own time range. The response omits hidden segments, so the
        segments it returns might not cover the entire requested time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_billing_view_segments(x_amz_target, request_options=request_options)
        )

    async def list_business_support_account_charges(
        self,
        x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Business Support charges broken down at the linked account level for a given billing month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_business_support_account_charges(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_business_support_subscription_history(
        self,
        x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the history of Business Support subscription contracts across accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_business_support_subscription_history(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_commitment_purchase_analyses(
        self,
        x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitment purchase analyses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_commitment_purchase_analyses(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_contractual_investment_summaries(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investment summaries within a specific private pricing contract. This operation is read-only and
        paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_contractual_investment_summaries(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_contractual_investments(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investments within a specific investment summary. This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_contractual_investments(x_amz_target, request_options=request_options)
        )

    async def list_cost_allocation_tag_backfill_history(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of your historical cost allocation tag backfill requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_cost_allocation_tag_backfill_history(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_cost_category_resource_associations(
        self,
        x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns resource associations of all cost categories defined in the account. You have the option to use
        CostCategoryArn to get the association for a specific cost category. ListCostCategoryResourceAssociations
        supports pagination. The request can have a MaxResults range up to 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_cost_category_resource_associations(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_custom_line_item_versions(
        self,
        *,
        body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomLineItemVersionsOutput:
        """A paginated call to get a list of all custom line item versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_line_item_versions(body=body, request_options=request_options)
        )

    async def list_custom_line_items(
        self,
        *,
        body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomLineItemsOutput:
        """A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't
        provide a billing period, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_custom_line_items(body=body, request_options=request_options))

    async def list_efficiency_metrics(
        self,
        x_amz_target: XAmzTargetListEfficiencyMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The
        metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and
        measures how effectively you're optimizing your Cloud resources. The operation supports both daily and monthly
        time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned
        as time-series data, enabling you to analyze trends in your cost optimization performance over the specified
        time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_efficiency_metrics(x_amz_target, request_options=request_options)
        )

    async def list_enrollment_statuses(
        self,
        x_amz_target: XAmzTargetListEnrollmentStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled
        under the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_enrollment_statuses(x_amz_target, request_options=request_options)
        )

    async def list_enterprise_support_linked_account_charges(
        self,
        x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns Support-eligible spend broken down at linked account level.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_enterprise_support_linked_account_charges(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_executions(
        self, x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the historical executions for the export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_executions(x_amz_target, request_options=request_options))

    async def list_invoice_summaries(
        self,
        x_amz_target: XAmzTargetListInvoiceSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves your invoice details programmatically, without line item details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_invoice_summaries(x_amz_target, request_options=request_options)
        )

    async def list_price_lists(
        self, x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns a list of Price List references that the requester if authorized to view, given a ServiceCode,
        CurrencyCode, and an EffectiveDate. Use without a RegionCode filter to list Price List references from all
        available Amazon Web Services Regions. Use with a RegionCode filter to get the Price List reference that's
        specific to a specific Amazon Web Services Region. You can use the PriceListArn from the response to get your
        preferred Price List files through the GetPriceListFileUrl API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; NotFoundException InternalErrorException ResourceNotFoundException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_price_lists(x_amz_target, request_options=request_options))

    async def list_pricing_plans(
        self,
        *,
        body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPricingPlansOutput:
        """A paginated call to get pricing plans for the given billing period. If you don't provide a billing period,
        the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_pricing_plans(body=body, request_options=request_options))

    async def list_pricing_plans_associated_with_pricing_rule(
        self,
        *,
        body: (
            ListPricingPlansAssociatedWithPricingRuleRequest
            | ListPricingPlansAssociatedWithPricingRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPricingPlansAssociatedWithPricingRuleOutput:
        """A list of the pricing plans that are associated with a pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pricing_plans_associated_with_pricing_rule(
                body=body, request_options=request_options
            ),
        )

    async def list_pricing_rules(
        self,
        *,
        body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPricingRulesOutput:
        """Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BillingconductorValidationException | BillingconductorAccessDeniedException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_pricing_rules(body=body, request_options=request_options))

    async def list_pricing_rules_associated_to_pricing_plan(
        self,
        *,
        body: (
            ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPricingRulesAssociatedToPricingPlanOutput:
        """Lists the pricing rules that are associated with a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pricing_rules_associated_to_pricing_plan(
                body=body, request_options=request_options
            ),
        )

    async def list_procurement_portal_suppliers(
        self,
        x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the suppliers configured for a specified procurement portal, including supplier identifiers and
        associated metadata. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_procurement_portal_suppliers(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_procurement_portals(
        self,
        x_amz_target: XAmzTargetListProcurementPortalsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order
        retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the
        supported document and attachment types. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_procurement_portals(x_amz_target, request_options=request_options)
        )

    async def list_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendationSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a concise representation of savings estimates for resources. Also returns de-duped savings across
        different types of recommendations. The following filters are not supported for this API: recommendationIds,
        resourceArns, and resourceIds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommendation_summaries(x_amz_target, request_options=request_options)
        )

    async def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of recommended actions that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_recommended_actions(x_amz_target, request_options=request_options)
        )

    async def list_resources_associated_to_custom_line_item(
        self,
        *,
        body: (
            ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResourcesAssociatedToCustomLineItemOutput:
        """List the resources that are associated to a custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_resources_associated_to_custom_line_item(
                body=body, request_options=request_options
            ),
        )

    async def list_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of your historical recommendation generations within the past 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_savings_plans_purchase_recommendation_generation(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_supplemental_tax_registrations(
        self,
        *,
        body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSupplementalTaxRegistrationsResponse:
        """Retrieves supplemental tax registrations for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_supplemental_tax_registrations(
                body=body, request_options=request_options
            ),
        )

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all available tables in data exports.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    async def list_tax_exemptions(
        self,
        *,
        body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTaxExemptionsResponse:
        """Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is
        tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_tax_exemptions(body=body, request_options=request_options))

    async def list_tax_registrations(
        self,
        *,
        body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTaxRegistrationsResponse:
        """Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to
        retrieve up to 100 accounts' tax registrations in one call (default 50).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``TaxValidationException | TaxResourceNotFoundException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_tax_registrations(body=body, request_options=request_options))

    async def provide_anomaly_feedback(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the feedback property of a given cost anomaly.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.provide_anomaly_feedback(x_amz_target, request_options=request_options)
        )

    async def put_supplemental_tax_registration(
        self,
        *,
        body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutSupplementalTaxRegistrationResponse:
        """Stores supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_supplemental_tax_registration(body=body, request_options=request_options)
        )

    async def put_tax_exemption(
        self,
        *,
        body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutTaxExemptionResponse:
        """Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM
        action is tax:UpdateExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException AttachmentUploadException; ValidationException
                CaseCreationLimitExceededException InternalServerException ResourceNotFoundException ``error`` is
                ``AttachmentUploadException | AccessDeniedException | TaxResourceNotFoundException |
                CaseCreationLimitExceededException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_tax_exemption(body=body, request_options=request_options))

    async def put_tax_inheritance(
        self,
        *,
        body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """The updated tax inheritance status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``TaxValidationException | TaxResourceNotFoundException | TaxConflictException |
                TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_tax_inheritance(body=body, request_options=request_options))

    async def put_tax_registration(
        self,
        *,
        body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutTaxRegistrationResponse:
        """Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll
        need to delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document.
        Georgia The valid personType values are Physical Person and Business. Indonesia PutTaxRegistration: The

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ValidationException ``error`` is
                ``TaxValidationException | TaxConflictException | TaxInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_tax_registration(body=body, request_options=request_options))

    async def redeem_credits(
        self, x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new
        credit is added to the account's credit ledger with the amount, validity period, and applicable products defined
        by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit
        application order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.redeem_credits(x_amz_target, request_options=request_options))

    async def return_savings_plan(
        self,
        *,
        body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReturnSavingsPlanResponse:
        """Returns the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.return_savings_plan(body=body, request_options=request_options))

    async def send_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Sends a validation request for a procurement portal preference. This
        operation initiates the validation process by issuing a validation code that confirms ownership and connectivity
        of the configured procurement portal endpoint. Use VerifyProcurementPortalValidation to submit the received code
        and complete validation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.send_procurement_portal_validation(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This
        enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; GenerationExistsException; LimitExceededException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_commitment_purchase_analysis(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_cost_allocation_tag_backfill(
        self,
        x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Request a cost allocation tag backfill. This will backfill the activation status (either active or inactive)
        for all tag keys from para:BackfillFrom up to the time this request is made. You can request a backfill once
        every 24 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BackfillLimitExceededException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_cost_allocation_tag_backfill(
                x_amz_target, request_options=request_options
            ),
        )

    async def start_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings
        Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You
        can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.
        StartSavingsPlansPurchaseRecommendationGeneration has no request syntax because no input parameters are needed
        to support this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; GenerationExistsException; LimitExceededException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_savings_plans_purchase_recommendation_generation(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def tag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """An API operation for adding one or more tags (key-value pairs) to a resource. You can use the TagResource
        operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is
        appended to the list of tags associated with the resource. If you specify a tag key that is already associated
        with the resource, the new tag value you specify replaces the previous value for that tag. Although the maximum
        number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException; TooManyTagsException ResourceNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_aws_cost_explorer_service_operations_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds the specified tags to the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``SavingsplansValidationException |
                SavingsplansServiceQuotaExceededException | SavingsplansResourceNotFoundException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
                body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    async def untag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_aws_cost_explorer_service_operations_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the specified tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``SavingsplansValidationException | SavingsplansResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
                body=body, request_options=request_options
            ),
        )

    async def update_billing_group(
        self,
        *,
        body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBillingGroupOutput:
        """This updates an existing billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_billing_group(body=body, request_options=request_options))

    async def update_billing_preferences(
        self,
        x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and
        has its own set of supported keys. The action sets the value for each provided key; keys not present in the
        request are unchanged. Sharing keys (RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING, and sharing keys under
        CREDIT_PREFERENCE_OPTIONS) may only be set by the management account of a consolidated billing family. The
        credit/{creditId}/status key may be set by member accounts for credits they own, or by the management account
        for any credit in the family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_billing_preferences(x_amz_target, request_options=request_options)
        )

    async def update_billing_transfer_preference(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBillingTransferPreferenceOutput:
        """Sets the auto billing group creation preference for a billing transfer. When the preference is enabled,
        Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the
        pricing plan that you specify, for each account that transfers its bill to the bill source account of this
        billing transfer. The preference applies only to billing groups that are created after you enable it. Enabling
        the preference requires the iam:CreateServiceLinkedRole permission. While a pricing plan is specified in an
        enabled preference, you can't delete that pricing plan.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_billing_transfer_preference(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def update_cost_allocation_tags_status(
        self,
        x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's
        updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't have any effect on
        the tag status (for example, activating the active tag).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_cost_allocation_tags_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_custom_line_item(
        self,
        *,
        body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCustomLineItemOutput:
        """Update an existing custom line item in the current or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_custom_line_item(body=body, request_options=request_options))

    async def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its
        recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your
        account to access its data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_enrollment_status(x_amz_target, request_options=request_options)
        )

    async def update_preferences(
        self,
        x_amz_target: XAmzTargetUpdatePreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_preferences(x_amz_target, request_options=request_options))

    async def update_pricing_plan(
        self,
        *,
        body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePricingPlanOutput:
        """This updates an existing pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_pricing_plan(body=body, request_options=request_options))

    async def update_pricing_rule(
        self,
        *,
        body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePricingRuleOutput:
        """Updates an existing pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorConflictException | BillingconductorThrottlingException |
                BillingconductorInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_pricing_rule(body=body, request_options=request_options))

    async def update_procurement_portal_preference_status(
        self,
        x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates the status of a procurement portal preference, including the
        activation state of e-invoice delivery and purchase order retrieval features.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_procurement_portal_preference_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def upgrade_account_plan(
        self,
        x_amz_target: XAmzTargetUpgradeAccountPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The account plan type for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upgrade_account_plan(x_amz_target, request_options=request_options))

    async def verify_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Submits a validation code to complete the validation of a procurement portal
        preference. Use this operation after calling SendProcurementPortalValidation to confirm ownership and
        connectivity of the configured procurement portal endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.verify_procurement_portal_validation(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_accounts(
        self,
        *,
        body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAccountsOutput, AssociateAccountsErrorBody]:
        """Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account
        IDs must be a part of the consolidated billing family during the current month, and not already associated with
        another billing group. The maximum number of accounts that can be associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/associate-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateAccountsRequest | AssociateAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateAccountsOutput],
            error_mapper=associate_accounts_error_mapper,
            request_options=request_options,
        )

    def associate_pricing_rules(
        self,
        *,
        body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePricingRulesOutput, AssociatePricingRulesErrorBody]:
        """Connects an array of PricingRuleArns to a defined PricingPlan. The maximum number PricingRuleArn that can be
        associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/associate-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociatePricingRulesOutput],
            error_mapper=associate_pricing_rules_error_mapper,
            request_options=request_options,
        )

    def batch_associate_resources_to_custom_line_item(
        self,
        *,
        body: (
            BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateResourcesToCustomLineItemOutput, BatchAssociateResourcesToCustomLineItemErrorBody]:
        """Associates a batch of resources to a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/batch-associate-resources-to-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchAssociateResourcesToCustomLineItemRequest
                    | BatchAssociateResourcesToCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchAssociateResourcesToCustomLineItemOutput],
            error_mapper=batch_associate_resources_to_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def batch_delete_tax_registration(
        self,
        *,
        body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteTaxRegistrationResponse, BatchDeleteTaxRegistrationErrorBody]:
        """Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up
        to five accounts in one batch. This API operation can't be used to delete your tax registration in Brazil. Use
        the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchDeleteTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteTaxRegistrationResponse],
            error_mapper=batch_delete_tax_registration_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_resources_from_custom_line_item(
        self,
        *,
        body: (
            BatchDisassociateResourcesFromCustomLineItemRequest
            | BatchDisassociateResourcesFromCustomLineItemRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateResourcesFromCustomLineItemOutput, BatchDisassociateResourcesFromCustomLineItemErrorBody
    ]:
        """Disassociates a batch of resources from a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/batch-disassociate-resources-from-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchDisassociateResourcesFromCustomLineItemRequest
                    | BatchDisassociateResourcesFromCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDisassociateResourcesFromCustomLineItemOutput],
            error_mapper=batch_disassociate_resources_from_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def batch_get_invoice_profile(
        self,
        x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetInvoiceProfileErrorBody]:
        """This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under
        the requester management account organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#BatchGetInvoiceProfile"),
            headers=[
                param[XAmzTargetBatchGetInvoiceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_invoice_profile_error_mapper,
            request_options=request_options,
        )

    def batch_get_tax_exemptions(
        self,
        *,
        body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetTaxExemptionsResponse, BatchGetTaxExemptionsErrorBody]:
        """Get the active tax exemptions for a given list of accounts. The IAM action is tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchGetTaxExemptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetTaxExemptionsResponse],
            error_mapper=batch_get_tax_exemptions_error_mapper,
            request_options=request_options,
        )

    def batch_put_tax_registration(
        self,
        *,
        body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutTaxRegistrationResponse, BatchPutTaxRegistrationErrorBody]:
        """Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax
        registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to
        delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document. Geo

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchPutTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutTaxRegistrationResponse],
            error_mapper=batch_put_tax_registration_error_mapper,
            request_options=request_options,
        )

    def create_billing_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBillingGroupOutput, CreateBillingGroupErrorBody]:
        """Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based
        off of the predefined pricing plan computation.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-billing-group"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreateBillingGroupRequest | CreateBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBillingGroupOutput],
            error_mapper=create_billing_group_error_mapper,
            request_options=request_options,
        )

    def create_custom_line_item(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomLineItemOutput, CreateCustomLineItemErrorBody]:
        """Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single
        billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-custom-line-item"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomLineItemOutput],
            error_mapper=create_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def create_pricing_plan(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePricingPlanOutput, CreatePricingPlanErrorBody]:
        """Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-pricing-plan"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreatePricingPlanRequest | CreatePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePricingPlanOutput],
            error_mapper=create_pricing_plan_error_mapper,
            request_options=request_options,
        )

    def create_pricing_rule(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePricingRuleOutput, CreatePricingRuleErrorBody]:
        """Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-pricing-rule"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreatePricingRuleRequest | CreatePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePricingRuleOutput],
            error_mapper=create_pricing_rule_error_mapper,
            request_options=request_options,
        )

    def create_savings_plan(
        self,
        *,
        body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSavingsPlanResponse, CreateSavingsPlanErrorBody]:
        """Creates a Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/CreateSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSavingsPlanResponse],
            error_mapper=create_savings_plan_error_mapper,
            request_options=request_options,
        )

    def delete_billing_group(
        self,
        *,
        body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteBillingGroupOutput, DeleteBillingGroupErrorBody]:
        """Deletes a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-billing-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteBillingGroupOutput],
            error_mapper=delete_billing_group_error_mapper,
            request_options=request_options,
        )

    def delete_custom_line_item(
        self,
        *,
        body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCustomLineItemOutput, DeleteCustomLineItemErrorBody]:
        """Deletes the custom line item identified by the given ARN in the current, or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-custom-line-item"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCustomLineItemOutput],
            error_mapper=delete_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def delete_pricing_plan(
        self,
        *,
        body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePricingPlanOutput, DeletePricingPlanErrorBody]:
        """Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete
        successfully.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-pricing-plan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePricingPlanRequest | DeletePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePricingPlanOutput],
            error_mapper=delete_pricing_plan_error_mapper,
            request_options=request_options,
        )

    def delete_pricing_rule(
        self,
        *,
        body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePricingRuleOutput, DeletePricingRuleErrorBody]:
        """Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-pricing-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePricingRuleRequest | DeletePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePricingRuleOutput],
            error_mapper=delete_pricing_rule_error_mapper,
            request_options=request_options,
        )

    def delete_queued_savings_plan(
        self,
        *,
        body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueuedSavingsPlanErrorBody]:
        """Deletes the queued purchase for the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DeleteQueuedSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queued_savings_plan_error_mapper,
            request_options=request_options,
        )

    def delete_supplemental_tax_registration(
        self,
        *,
        body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSupplementalTaxRegistrationErrorBody]:
        """Deletes a supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/DeleteSupplementalTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_supplemental_tax_registration_error_mapper,
            request_options=request_options,
        )

    def delete_tax_registration(
        self,
        *,
        body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTaxRegistrationErrorBody]:
        """Deletes tax registration for a single account. This API operation can't be used to delete your tax
        registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/DeleteTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_tax_registration_error_mapper,
            request_options=request_options,
        )

    def describe_budget_action_histories(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionHistoriesErrorBody]:
        """Describes a budget action history detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionHistories"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionHistoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_action_histories_error_mapper,
            request_options=request_options,
        )

    def describe_budget_notifications_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetNotificationsForAccountErrorBody]:
        """Lists the budget names and notifications that are associated with an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetNotificationsForAccount"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetNotificationsForAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_notifications_for_account_error_mapper,
            request_options=request_options,
        )

    def describe_budget_performance_history(
        self,
        x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetPerformanceHistoryErrorBody]:
        """Describes the history for DAILY, MONTHLY, and QUARTERLY budgets. Budget history isn't available for ANNUAL
        budgets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetPerformanceHistory"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetPerformanceHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_performance_history_error_mapper,
            request_options=request_options,
        )

    def describe_savings_plan_rates(
        self,
        *,
        body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlanRatesResponse, DescribeSavingsPlanRatesErrorBody]:
        """Describes the rates for a specific, existing Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlanRates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSavingsPlanRatesResponse],
            error_mapper=describe_savings_plan_rates_error_mapper,
            request_options=request_options,
        )

    def describe_savings_plans(
        self,
        *,
        body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansResponse, DescribeSavingsPlansErrorBody]:
        """Describes the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSavingsPlansResponse],
            error_mapper=describe_savings_plans_error_mapper,
            request_options=request_options,
        )

    def describe_savings_plans_offering_rates(
        self,
        *,
        body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansOfferingRatesResponse, DescribeSavingsPlansOfferingRatesErrorBody]:
        """Describes the offering rates for Savings Plans you might want to purchase.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlansOfferingRates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSavingsPlansOfferingRatesResponse],
            error_mapper=describe_savings_plans_offering_rates_error_mapper,
            request_options=request_options,
        )

    def describe_savings_plans_offerings(
        self,
        *,
        body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansOfferingsResponse, DescribeSavingsPlansOfferingsErrorBody]:
        """Describes the offerings for the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlansOfferings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSavingsPlansOfferingsResponse],
            error_mapper=describe_savings_plans_offerings_error_mapper,
            request_options=request_options,
        )

    def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeServicesErrorBody]:
        """Returns the metadata for one service or a list of the metadata for all services. Use this without a service
        code to get the service codes for all services. Use it with a service code, such as AmazonEC2, to get
        information specific to that service, such as the attribute names available for that service. For example, some
        of the attribute names available for EC2 are volumeType, maxIopsVolume, operation, locationType, and
        instanceCapacity10xlarge.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#DescribeServices"),
            headers=[
                param[XAmzTargetDescribeServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_services_error_mapper,
            request_options=request_options,
        )

    def disassociate_accounts(
        self,
        *,
        body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateAccountsOutput, DisassociateAccountsErrorBody]:
        """Removes the specified list of account IDs from the given billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/disassociate-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateAccountsRequest | DisassociateAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateAccountsOutput],
            error_mapper=disassociate_accounts_error_mapper,
            request_options=request_options,
        )

    def disassociate_pricing_rules(
        self,
        *,
        body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociatePricingRulesOutput, DisassociatePricingRulesErrorBody]:
        """Disassociates a list of pricing rules from a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/disassociate-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociatePricingRulesOutput],
            error_mapper=disassociate_pricing_rules_error_mapper,
            request_options=request_options,
        )

    def get_account_activity(
        self, x_amz_target: XAmzTargetGetAccountActivityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccountActivityErrorBody]:
        """Returns a specific activity record that is available to the customer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetAccountActivity"),
            headers=[
                param[XAmzTargetGetAccountActivityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_activity_error_mapper,
            request_options=request_options,
        )

    def get_account_plan_state(
        self, x_amz_target: XAmzTargetGetAccountPlanStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccountPlanStateErrorBody]:
        """This returns all of the information related to the state of the account plan related to Free Tier.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetAccountPlanState"),
            headers=[
                param[XAmzTargetGetAccountPlanStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_plan_state_error_mapper,
            request_options=request_options,
        )

    def get_approximate_usage_records(
        self,
        x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApproximateUsageRecordsErrorBody]:
        """Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApproximateUsageRecords"),
            headers=[
                param[XAmzTargetGetApproximateUsageRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_approximate_usage_records_error_mapper,
            request_options=request_options,
        )

    def get_attribute_values(
        self, x_amz_target: XAmzTargetGetAttributeValuesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAttributeValuesErrorBody]:
        """Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For
        a list of available attributes, see Offer File Definitions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetAttributeValues"),
            headers=[
                param[XAmzTargetGetAttributeValuesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_attribute_values_error_mapper,
            request_options=request_options,
        )

    def get_billing_group_cost_report(
        self,
        *,
        body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBillingGroupCostReportOutput, GetBillingGroupCostReportErrorBody]:
        """Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro
        forma cost) by Amazon Web Services service for a specific billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/get-billing-group-cost-report"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBillingGroupCostReportOutput],
            error_mapper=get_billing_group_cost_report_error_mapper,
            request_options=request_options,
        )

    def get_billing_preferences(
        self, x_amz_target: XAmzTargetGetBillingPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillingPreferencesErrorBody]:
        """Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability:
        which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical
        record of sharing changes, and per-credit options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetBillingPreferences"),
            headers=[
                param[XAmzTargetGetBillingPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_billing_preferences_error_mapper,
            request_options=request_options,
        )

    def get_billing_transfer_preference(
        self,
        *,
        body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBillingTransferPreferenceOutput, GetBillingTransferPreferenceErrorBody]:
        """Retrieves the auto billing group creation preference for a billing transfer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/get-billing-transfer-preference"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBillingTransferPreferenceOutput],
            error_mapper=get_billing_transfer_preference_error_mapper,
            request_options=request_options,
        )

    def get_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommitmentPurchaseAnalysisErrorBody]:
        """Retrieves a commitment purchase analysis result based on the AnalysisId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommitmentPurchaseAnalysis"),
            headers=[
                param[XAmzTargetGetCommitmentPurchaseAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_commitment_purchase_analysis_error_mapper,
            request_options=request_options,
        )

    def get_contract_information(
        self,
        x_amz_target: XAmzTargetGetContractInformationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContractInformationErrorBody]:
        """Returns information about a specific private pricing contract, including its term (duration), eligible payer
        accounts, investment accounts, and legal entities. This operation is read-only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetContractInformation"),
            headers=[
                param[XAmzTargetGetContractInformationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_contract_information_error_mapper,
            request_options=request_options,
        )

    def get_cost_and_usage_comparisons(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageComparisonsErrorBody]:
        """Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you
        have enabled multi-year data at monthly granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsageComparisons"),
            headers=[
                param[XAmzTargetGetCostAndUsageComparisonsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_and_usage_comparisons_error_mapper,
            request_options=request_options,
        )

    def get_cost_comparison_drivers(
        self,
        x_amz_target: XAmzTargetGetCostComparisonDriversOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostComparisonDriversErrorBody]:
        """Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage
        changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly
        granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostComparisonDrivers"),
            headers=[
                param[XAmzTargetGetCostComparisonDriversOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_comparison_drivers_error_mapper,
            request_options=request_options,
        )

    def get_credit_allocation_history(
        self,
        x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCreditAllocationHistoryErrorBody]:
        """Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's
        bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports
        pagination and optional filtering to a single credit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetCreditAllocationHistory"
            ),
            headers=[
                param[XAmzTargetGetCreditAllocationHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_credit_allocation_history_error_mapper,
            request_options=request_options,
        )

    def get_credits(
        self, x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCreditsErrorBody]:
        """Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its
        identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled
        status. When the caller is the management account of a consolidated billing family and payerAccountFlag is true,
        the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by
        the account specified in accountId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetCredits"),
            headers=[
                param[XAmzTargetGetCreditsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_credits_error_mapper,
            request_options=request_options,
        )

    def get_enterprise_support_charge_summary(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnterpriseSupportChargeSummaryErrorBody]:
        """Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support
        profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetEnterpriseSupportChargeSummary"
            ),
            headers=[
                param[XAmzTargetGetEnterpriseSupportChargeSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_enterprise_support_charge_summary_error_mapper,
            request_options=request_options,
        )

    def get_enterprise_support_contract_details(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnterpriseSupportContractDetailsErrorBody]:
        """Returns Enterprise Support contract details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetEnterpriseSupportContractDetails"
            ),
            headers=[
                param[XAmzTargetGetEnterpriseSupportContractDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_enterprise_support_contract_details_error_mapper,
            request_options=request_options,
        )

    def get_execution(
        self, x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExecutionErrorBody]:
        """Exports data based on the source data update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetExecution"),
            headers=[
                param[XAmzTargetGetExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_execution_error_mapper,
            request_options=request_options,
        )

    def get_free_tier_usage(
        self, x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFreeTierUsageErrorBody]:
        """Returns a list of all Free Tier usage objects that match your filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetFreeTierUsage"),
            headers=[
                param[XAmzTargetGetFreeTierUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_free_tier_usage_error_mapper,
            request_options=request_options,
        )

    def get_invoice_pdf(
        self, x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInvoicePdfErrorBody]:
        """Returns a URL to download the invoice document and supplemental documents associated with an invoice. The
        URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated
        invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated
        invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the
        invoicing:GetInvoicePDF policy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#GetInvoicePDF"),
            headers=[
                param[XAmzTargetGetInvoicePdfOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_invoice_pdf_error_mapper,
            request_options=request_options,
        )

    def get_preferences(
        self, x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPreferencesErrorBody]:
        """Returns a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented—estimated savings after
        discounts or estimated savings before discounts, for example.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#GetPreferences"),
            headers=[
                param[XAmzTargetGetPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_preferences_error_mapper,
            request_options=request_options,
        )

    def get_price_list_file_url(
        self, x_amz_target: XAmzTargetGetPriceListFileUrlOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPriceListFileUrlErrorBody]:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns the URL that you can retrieve your Price List file from. This URL is based on the PriceListArn and
        FileFormat that you retrieve from the ListPriceLists response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetPriceListFileUrl"),
            headers=[
                param[XAmzTargetGetPriceListFileUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_price_list_file_url_error_mapper,
            request_options=request_options,
        )

    def get_products(
        self, x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProductsErrorBody]:
        """Returns a list of all products that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetProducts"),
            headers=[
                param[XAmzTargetGetProductsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_products_error_mapper,
            request_options=request_options,
        )

    def get_reservation_coverage(
        self,
        x_amz_target: XAmzTargetGetReservationCoverageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationCoverageErrorBody]:
        """Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic
        Compute Cloud, Amazon ElastiCache, Amazon Relational Database Service, or Amazon Redshift usage is covered by a
        reservation. An organization's management account can see the coverage of the associated member accounts. This
        supports dimensions, cost categories, and nested expressions. For any time period, you can filter data about
        reservation usage by the following dimensions: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION INSTANCE_TYPE
        LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION SERVICE TAG TENANCY To determine valid values for a dimension,
        use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationCoverage"),
            headers=[
                param[XAmzTargetGetReservationCoverageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_reservation_coverage_error_mapper,
            request_options=request_options,
        )

    def get_reservation_utilization(
        self,
        x_amz_target: XAmzTargetGetReservationUtilizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationUtilizationErrorBody]:
        """Retrieves the reservation utilization for your account. Management account in an organization have access to
        member accounts. You can filter data by dimensions in a time period. You can use GetDimensionValues to determine
        the possible dimension values. Currently, you can group only by SUBSCRIPTION_ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationUtilization"),
            headers=[
                param[XAmzTargetGetReservationUtilizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_reservation_utilization_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self, x_amz_target: XAmzTargetGetResourcePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Returns the resource-based policy document attached to the resource in JSON format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_savings_plan_purchase_recommendation_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlanPurchaseRecommendationDetailsErrorBody]:
        """Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that
        construct the cost, coverage, and utilization charts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlanPurchaseRecommendationDetails"),
            headers=[
                param[XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_savings_plan_purchase_recommendation_details_error_mapper,
            request_options=request_options,
        )

    def get_savings_plans_coverage(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansCoverageErrorBody]:
        """Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is
        covered by a Savings Plan. An organization’s management account can see the coverage of the associated member
        accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter
        data for Savings Plans usage with the following dimensions: LINKED_ACCOUNT REGION SERVICE INSTANCE_FAMILY To
        determine valid values for a dimension, use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansCoverage"),
            headers=[
                param[XAmzTargetGetSavingsPlansCoverageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_savings_plans_coverage_error_mapper,
            request_options=request_options,
        )

    def get_savings_plans_utilization(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansUtilizationErrorBody]:
        """Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly
        granularity. Management account in an organization have access to member accounts. You can use
        GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. You can't group by any dimension
        values for GetSavingsPlansUtilization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansUtilization"),
            headers=[
                param[XAmzTargetGetSavingsPlansUtilizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_savings_plans_utilization_error_mapper,
            request_options=request_options,
        )

    def get_savings_plans_utilization_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansUtilizationDetailsErrorBody]:
        """Retrieves attribute data along with aggregate utilization and savings data for a given time period. This
        doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a
        single response similar to GetSavingsPlanUtilization, but you have the option to make multiple calls to
        GetSavingsPlanUtilizationDetails by providing individual dates. You can use GetDimensionValues in SAVINGS_PLANS
        to determine the possible dimension values. GetSavingsPlanUtilizationDetails internally groups data by
        SavingsPlansArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansUtilizationDetails"),
            headers=[
                param[XAmzTargetGetSavingsPlansUtilizationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_savings_plans_utilization_details_error_mapper,
            request_options=request_options,
        )

    def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTableErrorBody]:
        """Returns the metadata for the specified table and table properties. This includes the list of columns in the
        table schema, their data types, and column descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetTable"),
            headers=[
                param[XAmzTargetGetTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_table_error_mapper,
            request_options=request_options,
        )

    def get_tax_exemption_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTaxExemptionTypesResponse, GetTaxExemptionTypesErrorBody]:
        """Get supported tax exemption types. The IAM action is tax:GetExemptions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxExemptionTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaxExemptionTypesResponse],
            error_mapper=get_tax_exemption_types_error_mapper,
            request_options=request_options,
        )

    def get_tax_inheritance(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTaxInheritanceResponse, GetTaxInheritanceErrorBody]:
        """The get account tax inheritance status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxInheritance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaxInheritanceResponse],
            error_mapper=get_tax_inheritance_error_mapper,
            request_options=request_options,
        )

    def get_tax_registration(
        self,
        *,
        body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaxRegistrationResponse, GetTaxRegistrationErrorBody]:
        """Retrieves tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaxRegistrationResponse],
            error_mapper=get_tax_registration_error_mapper,
            request_options=request_options,
        )

    def get_tax_registration_document(
        self,
        *,
        body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaxRegistrationDocumentResponse, GetTaxRegistrationDocumentErrorBody]:
        """Downloads your tax documents to the Amazon S3 bucket that you specify in your request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxRegistrationDocument"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaxRegistrationDocumentResponse],
            error_mapper=get_tax_registration_document_error_mapper,
            request_options=request_options,
        )

    def list_account_activities(
        self, x_amz_target: XAmzTargetListAccountActivitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListAccountActivitiesErrorBody]:
        """Returns a list of activities that are available. This operation supports pagination and filtering by status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#ListAccountActivities"),
            headers=[
                param[XAmzTargetListAccountActivitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_activities_error_mapper,
            request_options=request_options,
        )

    def list_account_associations(
        self,
        *,
        body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountAssociationsOutput, ListAccountAssociationsErrorBody]:
        """This is a paginated call to list linked accounts that are linked to the payer account for the specified time
        period. If no information is provided, the current billing period is used. The response will optionally include
        the billing group that's associated with the linked account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-account-associations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountAssociationsOutput],
            error_mapper=list_account_associations_error_mapper,
            request_options=request_options,
        )

    def list_bill_estimate_commitments(
        self,
        x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateCommitmentsErrorBody]:
        """Lists the commitments associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateCommitments"
            ),
            headers=[
                param[XAmzTargetListBillEstimateCommitmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_estimate_commitments_error_mapper,
            request_options=request_options,
        )

    def list_bill_estimate_input_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateInputCommitmentModificationsErrorBody]:
        """Lists the input commitment modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateInputCommitmentModifications"
            ),
            headers=[
                param[XAmzTargetListBillEstimateInputCommitmentModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_estimate_input_commitment_modifications_error_mapper,
            request_options=request_options,
        )

    def list_bill_estimate_input_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateInputUsageModificationsErrorBody]:
        """Lists the input usage modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateInputUsageModifications"
            ),
            headers=[
                param[XAmzTargetListBillEstimateInputUsageModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_estimate_input_usage_modifications_error_mapper,
            request_options=request_options,
        )

    def list_bill_estimate_line_items(
        self,
        x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateLineItemsErrorBody]:
        """Lists the line items associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateLineItems"
            ),
            headers=[
                param[XAmzTargetListBillEstimateLineItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_estimate_line_items_error_mapper,
            request_options=request_options,
        )

    def list_billing_group_cost_reports(
        self,
        *,
        body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupCostReportsOutput, ListBillingGroupCostReportsErrorBody]:
        """A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon
        Web Services charges based on the associated pricing plan of a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-billing-group-cost-reports"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBillingGroupCostReportsOutput],
            error_mapper=list_billing_group_cost_reports_error_mapper,
            request_options=request_options,
        )

    def list_billing_groups(
        self,
        *,
        body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupsOutput, ListBillingGroupsErrorBody]:
        """A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a
        billing group, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-billing-groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBillingGroupsRequest | ListBillingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBillingGroupsOutput],
            error_mapper=list_billing_groups_error_mapper,
            request_options=request_options,
        )

    def list_billing_view_segments(
        self,
        x_amz_target: XAmzTargetListBillingViewSegmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillingViewSegmentsErrorBody]:
        """Lists the segments of a billing view over a given time period. Each segment identifies the billing domain
        (PRO_FORMA or BILLABLE) and the account relationships that apply during its time range. If you don't provide an
        arn, the response includes segments for the caller's PRIMARY billing view. If a mid-period change occurs, the
        response includes multiple segments, each with its own time range. The response omits hidden segments, so the
        segments it returns might not cover the entire requested time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListBillingViewSegments"),
            headers=[
                param[XAmzTargetListBillingViewSegmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_billing_view_segments_error_mapper,
            request_options=request_options,
        )

    def list_business_support_account_charges(
        self,
        x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBusinessSupportAccountChargesErrorBody]:
        """Returns Business Support charges broken down at the linked account level for a given billing month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListBusinessSupportAccountCharges"
            ),
            headers=[
                param[XAmzTargetListBusinessSupportAccountChargesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_business_support_account_charges_error_mapper,
            request_options=request_options,
        )

    def list_business_support_subscription_history(
        self,
        x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBusinessSupportSubscriptionHistoryErrorBody]:
        """Returns the history of Business Support subscription contracts across accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListBusinessSupportSubscriptionHistory"
            ),
            headers=[
                param[XAmzTargetListBusinessSupportSubscriptionHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_business_support_subscription_history_error_mapper,
            request_options=request_options,
        )

    def list_commitment_purchase_analyses(
        self,
        x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCommitmentPurchaseAnalysesErrorBody]:
        """Lists the commitment purchase analyses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCommitmentPurchaseAnalyses"),
            headers=[
                param[XAmzTargetListCommitmentPurchaseAnalysesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_commitment_purchase_analyses_error_mapper,
            request_options=request_options,
        )

    def list_contractual_investment_summaries(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentSummariesErrorBody]:
        """Lists the investment summaries within a specific private pricing contract. This operation is read-only and
        paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestmentSummaries"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contractual_investment_summaries_error_mapper,
            request_options=request_options,
        )

    def list_contractual_investments(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentsErrorBody]:
        """Lists the investments within a specific investment summary. This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestments"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contractual_investments_error_mapper,
            request_options=request_options,
        )

    def list_cost_allocation_tag_backfill_history(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostAllocationTagBackfillHistoryErrorBody]:
        """Retrieves a list of your historical cost allocation tag backfill requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostAllocationTagBackfillHistory"),
            headers=[
                param[XAmzTargetListCostAllocationTagBackfillHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_cost_allocation_tag_backfill_history_error_mapper,
            request_options=request_options,
        )

    def list_cost_category_resource_associations(
        self,
        x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryResourceAssociationsErrorBody]:
        """Returns resource associations of all cost categories defined in the account. You have the option to use
        CostCategoryArn to get the association for a specific cost category. ListCostCategoryResourceAssociations
        supports pagination. The request can have a MaxResults range up to 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostCategoryResourceAssociations"),
            headers=[
                param[XAmzTargetListCostCategoryResourceAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_cost_category_resource_associations_error_mapper,
            request_options=request_options,
        )

    def list_custom_line_item_versions(
        self,
        *,
        body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomLineItemVersionsOutput, ListCustomLineItemVersionsErrorBody]:
        """A paginated call to get a list of all custom line item versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-custom-line-item-versions"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomLineItemVersionsOutput],
            error_mapper=list_custom_line_item_versions_error_mapper,
            request_options=request_options,
        )

    def list_custom_line_items(
        self,
        *,
        body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomLineItemsOutput, ListCustomLineItemsErrorBody]:
        """A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't
        provide a billing period, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-custom-line-items"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomLineItemsOutput],
            error_mapper=list_custom_line_items_error_mapper,
            request_options=request_options,
        )

    def list_efficiency_metrics(
        self, x_amz_target: XAmzTargetListEfficiencyMetricsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEfficiencyMetricsErrorBody]:
        """Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The
        metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and
        measures how effectively you're optimizing your Cloud resources. The operation supports both daily and monthly
        time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned
        as time-series data, enabling you to analyze trends in your cost optimization performance over the specified
        time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListEfficiencyMetrics"),
            headers=[
                param[XAmzTargetListEfficiencyMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_efficiency_metrics_error_mapper,
            request_options=request_options,
        )

    def list_enrollment_statuses(
        self,
        x_amz_target: XAmzTargetListEnrollmentStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEnrollmentStatusesErrorBody]:
        """Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled
        under the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListEnrollmentStatuses"),
            headers=[
                param[XAmzTargetListEnrollmentStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_enrollment_statuses_error_mapper,
            request_options=request_options,
        )

    def list_enterprise_support_linked_account_charges(
        self,
        x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEnterpriseSupportLinkedAccountChargesErrorBody]:
        """Returns Support-eligible spend broken down at linked account level.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListEnterpriseSupportLinkedAccountCharges"
            ),
            headers=[
                param[XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_enterprise_support_linked_account_charges_error_mapper,
            request_options=request_options,
        )

    def list_executions(
        self, x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExecutionsErrorBody]:
        """Lists the historical executions for the export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListExecutions"),
            headers=[
                param[XAmzTargetListExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_executions_error_mapper,
            request_options=request_options,
        )

    def list_invoice_summaries(
        self, x_amz_target: XAmzTargetListInvoiceSummariesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInvoiceSummariesErrorBody]:
        """Retrieves your invoice details programmatically, without line item details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListInvoiceSummaries"),
            headers=[
                param[XAmzTargetListInvoiceSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_invoice_summaries_error_mapper,
            request_options=request_options,
        )

    def list_price_lists(
        self, x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPriceListsErrorBody]:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns a list of Price List references that the requester if authorized to view, given a ServiceCode,
        CurrencyCode, and an EffectiveDate. Use without a RegionCode filter to list Price List references from all
        available Amazon Web Services Regions. Use with a RegionCode filter to get the Price List reference that's
        specific to a specific Amazon Web Services Region. You can use the PriceListArn from the response to get your
        preferred Price List files through the GetPriceListFileUrl API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#ListPriceLists"),
            headers=[
                param[XAmzTargetListPriceListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_price_lists_error_mapper,
            request_options=request_options,
        )

    def list_pricing_plans(
        self,
        *,
        body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingPlansOutput, ListPricingPlansErrorBody]:
        """A paginated call to get pricing plans for the given billing period. If you don't provide a billing period,
        the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-pricing-plans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPricingPlansRequest | ListPricingPlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPricingPlansOutput],
            error_mapper=list_pricing_plans_error_mapper,
            request_options=request_options,
        )

    def list_pricing_plans_associated_with_pricing_rule(
        self,
        *,
        body: (
            ListPricingPlansAssociatedWithPricingRuleRequest
            | ListPricingPlansAssociatedWithPricingRuleRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingPlansAssociatedWithPricingRuleOutput, ListPricingPlansAssociatedWithPricingRuleErrorBody]:
        """A list of the pricing plans that are associated with a pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-pricing-plans-associated-with-pricing-rule"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListPricingPlansAssociatedWithPricingRuleRequest
                    | ListPricingPlansAssociatedWithPricingRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPricingPlansAssociatedWithPricingRuleOutput],
            error_mapper=list_pricing_plans_associated_with_pricing_rule_error_mapper,
            request_options=request_options,
        )

    def list_pricing_rules(
        self,
        *,
        body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingRulesOutput, ListPricingRulesErrorBody]:
        """Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPricingRulesRequest | ListPricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPricingRulesOutput],
            error_mapper=list_pricing_rules_error_mapper,
            request_options=request_options,
        )

    def list_pricing_rules_associated_to_pricing_plan(
        self,
        *,
        body: (
            ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingRulesAssociatedToPricingPlanOutput, ListPricingRulesAssociatedToPricingPlanErrorBody]:
        """Lists the pricing rules that are associated with a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-pricing-rules-associated-to-pricing-plan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListPricingRulesAssociatedToPricingPlanRequest
                    | ListPricingRulesAssociatedToPricingPlanRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPricingRulesAssociatedToPricingPlanOutput],
            error_mapper=list_pricing_rules_associated_to_pricing_plan_error_mapper,
            request_options=request_options,
        )

    def list_procurement_portal_suppliers(
        self,
        x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalSuppliersErrorBody]:
        """Returns the suppliers configured for a specified procurement portal, including supplier identifiers and
        associated metadata. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#ListProcurementPortalSuppliers"
            ),
            headers=[
                param[XAmzTargetListProcurementPortalSuppliersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_procurement_portal_suppliers_error_mapper,
            request_options=request_options,
        )

    def list_procurement_portals(
        self,
        x_amz_target: XAmzTargetListProcurementPortalsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalsErrorBody]:
        """Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order
        retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the
        supported document and attachment types. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListProcurementPortals"),
            headers=[
                param[XAmzTargetListProcurementPortalsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_procurement_portals_error_mapper,
            request_options=request_options,
        )

    def list_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendationSummariesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendationSummariesErrorBody]:
        """Returns a concise representation of savings estimates for resources. Also returns de-duped savings across
        different types of recommendations. The following filters are not supported for this API: recommendationIds,
        resourceArns, and resourceIds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListRecommendationSummaries"),
            headers=[
                param[XAmzTargetListRecommendationSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_recommendation_summaries_error_mapper,
            request_options=request_options,
        )

    def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionsErrorBody]:
        """Returns a list of recommended actions that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.denary("/#ListRecommendedActions"),
            headers=[
                param[XAmzTargetListRecommendedActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_recommended_actions_error_mapper,
            request_options=request_options,
        )

    def list_resources_associated_to_custom_line_item(
        self,
        *,
        body: (
            ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourcesAssociatedToCustomLineItemOutput, ListResourcesAssociatedToCustomLineItemErrorBody]:
        """List the resources that are associated to a custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-resources-associated-to-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListResourcesAssociatedToCustomLineItemRequest
                    | ListResourcesAssociatedToCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResourcesAssociatedToCustomLineItemOutput],
            error_mapper=list_resources_associated_to_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def list_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSavingsPlansPurchaseRecommendationGenerationErrorBody]:
        """Retrieves a list of your historical recommendation generations within the past 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSavingsPlansPurchaseRecommendationGeneration"),
            headers=[
                param[XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_savings_plans_purchase_recommendation_generation_error_mapper,
            request_options=request_options,
        )

    def list_supplemental_tax_registrations(
        self,
        *,
        body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSupplementalTaxRegistrationsResponse, ListSupplementalTaxRegistrationsErrorBody]:
        """Retrieves supplemental tax registrations for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListSupplementalTaxRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSupplementalTaxRegistrationsResponse],
            error_mapper=list_supplemental_tax_registrations_error_mapper,
            request_options=request_options,
        )

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """Lists all available tables in data exports.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    def list_tax_exemptions(
        self,
        *,
        body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaxExemptionsResponse, ListTaxExemptionsErrorBody]:
        """Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is
        tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListTaxExemptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTaxExemptionsResponse],
            error_mapper=list_tax_exemptions_error_mapper,
            request_options=request_options,
        )

    def list_tax_registrations(
        self,
        *,
        body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaxRegistrationsResponse, ListTaxRegistrationsErrorBody]:
        """Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to
        retrieve up to 100 accounts' tax registrations in one call (default 50).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListTaxRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTaxRegistrationsResponse],
            error_mapper=list_tax_registrations_error_mapper,
            request_options=request_options,
        )

    def provide_anomaly_feedback(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvideAnomalyFeedbackErrorBody]:
        """Modifies the feedback property of a given cost anomaly.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ProvideAnomalyFeedback"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=provide_anomaly_feedback_error_mapper,
            request_options=request_options,
        )

    def put_supplemental_tax_registration(
        self,
        *,
        body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSupplementalTaxRegistrationResponse, PutSupplementalTaxRegistrationErrorBody]:
        """Stores supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutSupplementalTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutSupplementalTaxRegistrationResponse],
            error_mapper=put_supplemental_tax_registration_error_mapper,
            request_options=request_options,
        )

    def put_tax_exemption(
        self,
        *,
        body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutTaxExemptionResponse, PutTaxExemptionErrorBody]:
        """Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM
        action is tax:UpdateExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxExemption"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTaxExemptionRequest | PutTaxExemptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutTaxExemptionResponse],
            error_mapper=put_tax_exemption_error_mapper,
            request_options=request_options,
        )

    def put_tax_inheritance(
        self,
        *,
        body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutTaxInheritanceErrorBody]:
        """The updated tax inheritance status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxInheritance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_tax_inheritance_error_mapper,
            request_options=request_options,
        )

    def put_tax_registration(
        self,
        *,
        body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutTaxRegistrationResponse, PutTaxRegistrationErrorBody]:
        """Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll
        need to delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document.
        Georgia The valid personType values are Physical Person and Business. Indonesia PutTaxRegistration: The

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutTaxRegistrationResponse],
            error_mapper=put_tax_registration_error_mapper,
            request_options=request_options,
        )

    def redeem_credits(
        self, x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RedeemCreditsErrorBody]:
        """Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new
        credit is added to the account's credit ledger with the amount, validity period, and applicable products defined
        by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit
        application order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#RedeemCredits"),
            headers=[
                param[XAmzTargetRedeemCreditsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=redeem_credits_error_mapper,
            request_options=request_options,
        )

    def return_savings_plan(
        self,
        *,
        body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReturnSavingsPlanResponse, ReturnSavingsPlanErrorBody]:
        """Returns the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/ReturnSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReturnSavingsPlanResponse],
            error_mapper=return_savings_plan_error_mapper,
            request_options=request_options,
        )

    def send_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendProcurementPortalValidationErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Sends a validation request for a procurement portal preference. This
        operation initiates the validation process by issuing a validation code that confirms ownership and connectivity
        of the configured procurement portal endpoint. Use VerifyProcurementPortalValidation to submit the received code
        and complete validation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#SendProcurementPortalValidation"
            ),
            headers=[
                param[XAmzTargetSendProcurementPortalValidationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=send_procurement_portal_validation_error_mapper,
            request_options=request_options,
        )

    def start_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCommitmentPurchaseAnalysisErrorBody]:
        """Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This
        enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCommitmentPurchaseAnalysis"),
            headers=[
                param[XAmzTargetStartCommitmentPurchaseAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_commitment_purchase_analysis_error_mapper,
            request_options=request_options,
        )

    def start_cost_allocation_tag_backfill(
        self,
        x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCostAllocationTagBackfillErrorBody]:
        """Request a cost allocation tag backfill. This will backfill the activation status (either active or inactive)
        for all tag keys from para:BackfillFrom up to the time this request is made. You can request a backfill once
        every 24 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCostAllocationTagBackfill"),
            headers=[
                param[XAmzTargetStartCostAllocationTagBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_cost_allocation_tag_backfill_error_mapper,
            request_options=request_options,
        )

    def start_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartSavingsPlansPurchaseRecommendationGenerationErrorBody]:
        """Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings
        Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You
        can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.
        StartSavingsPlansPurchaseRecommendationGeneration has no request syntax because no input parameters are needed
        to support this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSavingsPlansPurchaseRecommendationGeneration"),
            headers=[
                param[XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_savings_plans_purchase_recommendation_generation_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceAwsCostExplorerServiceOperationsApiErrorBody]:
        """An API operation for adding one or more tags (key-value pairs) to a resource. You can use the TagResource
        operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is
        appended to the list of tags associated with the resource. If you specify a tag key that is already associated
        with the resource, the new tag value you specify replaces the previous value for that tag. Although the maximum
        number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_aws_cost_explorer_service_operations_api_error_mapper,
            request_options=request_options,
        )

    def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody]:
        """Adds the specified tags to the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceAwsCostExplorerServiceOperationsApiErrorBody]:
        """Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_aws_cost_explorer_service_operations_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error_mapper,
            request_options=request_options,
        )

    def update_billing_group(
        self,
        *,
        body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingGroupOutput, UpdateBillingGroupErrorBody]:
        """This updates an existing billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-billing-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBillingGroupOutput],
            error_mapper=update_billing_group_error_mapper,
            request_options=request_options,
        )

    def update_billing_preferences(
        self,
        x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBillingPreferencesErrorBody]:
        """Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and
        has its own set of supported keys. The action sets the value for each provided key; keys not present in the
        request are unchanged. Sharing keys (RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING, and sharing keys under
        CREDIT_PREFERENCE_OPTIONS) may only be set by the management account of a consolidated billing family. The
        credit/{creditId}/status key may be set by member accounts for credits they own, or by the management account
        for any credit in the family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#UpdateBillingPreferences"),
            headers=[
                param[XAmzTargetUpdateBillingPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_billing_preferences_error_mapper,
            request_options=request_options,
        )

    def update_billing_transfer_preference(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingTransferPreferenceOutput, UpdateBillingTransferPreferenceErrorBody]:
        """Sets the auto billing group creation preference for a billing transfer. When the preference is enabled,
        Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the
        pricing plan that you specify, for each account that transfers its bill to the bill source account of this
        billing transfer. The preference applies only to billing groups that are created after you enable it. Enabling
        the preference requires the iam:CreateServiceLinkedRole permission. While a pricing plan is specified in an
        enabled preference, you can't delete that pricing plan.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/update-billing-transfer-preference"
            ),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBillingTransferPreferenceOutput],
            error_mapper=update_billing_transfer_preference_error_mapper,
            request_options=request_options,
        )

    def update_cost_allocation_tags_status(
        self,
        x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCostAllocationTagsStatusErrorBody]:
        """Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's
        updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't have any effect on
        the tag status (for example, activating the active tag).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCostAllocationTagsStatus"),
            headers=[
                param[XAmzTargetUpdateCostAllocationTagsStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cost_allocation_tags_status_error_mapper,
            request_options=request_options,
        )

    def update_custom_line_item(
        self,
        *,
        body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomLineItemOutput, UpdateCustomLineItemErrorBody]:
        """Update an existing custom line item in the current or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-custom-line-item"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCustomLineItemOutput],
            error_mapper=update_custom_line_item_error_mapper,
            request_options=request_options,
        )

    def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]:
        """Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its
        recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your
        account to access its data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#UpdateEnrollmentStatus"),
            headers=[
                param[XAmzTargetUpdateEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_enrollment_status_error_mapper,
            request_options=request_options,
        )

    def update_preferences(
        self, x_amz_target: XAmzTargetUpdatePreferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePreferencesErrorBody]:
        """Updates a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#UpdatePreferences"),
            headers=[
                param[XAmzTargetUpdatePreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_preferences_error_mapper,
            request_options=request_options,
        )

    def update_pricing_plan(
        self,
        *,
        body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePricingPlanOutput, UpdatePricingPlanErrorBody]:
        """This updates an existing pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-pricing-plan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePricingPlanOutput],
            error_mapper=update_pricing_plan_error_mapper,
            request_options=request_options,
        )

    def update_pricing_rule(
        self,
        *,
        body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePricingRuleOutput, UpdatePricingRuleErrorBody]:
        """Updates an existing pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-pricing-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePricingRuleOutput],
            error_mapper=update_pricing_rule_error_mapper,
            request_options=request_options,
        )

    def update_procurement_portal_preference_status(
        self,
        x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProcurementPortalPreferenceStatusErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates the status of a procurement portal preference, including the
        activation state of e-invoice delivery and purchase order retrieval features.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#UpdateProcurementPortalPreferenceStatus"
            ),
            headers=[
                param[XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_procurement_portal_preference_status_error_mapper,
            request_options=request_options,
        )

    def upgrade_account_plan(
        self, x_amz_target: XAmzTargetUpgradeAccountPlanOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpgradeAccountPlanErrorBody]:
        """The account plan type for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#UpgradeAccountPlan"),
            headers=[
                param[XAmzTargetUpgradeAccountPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=upgrade_account_plan_error_mapper,
            request_options=request_options,
        )

    def verify_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifyProcurementPortalValidationErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Submits a validation code to complete the validation of a procurement portal
        preference. Use this operation after calling SendProcurementPortalValidation to confirm ownership and
        connectivity of the configured procurement portal endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#VerifyProcurementPortalValidation"
            ),
            headers=[
                param[XAmzTargetVerifyProcurementPortalValidationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_procurement_portal_validation_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_accounts(
        self,
        *,
        body: AssociateAccountsRequest | AssociateAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAccountsOutput, AssociateAccountsErrorBody]:
        """Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account
        IDs must be a part of the consolidated billing family during the current month, and not already associated with
        another billing group. The maximum number of accounts that can be associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/associate-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociateAccountsRequest | AssociateAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateAccountsOutput],
            error_mapper=associate_accounts_error_mapper,
            request_options=request_options,
        )

    async def associate_pricing_rules(
        self,
        *,
        body: AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePricingRulesOutput, AssociatePricingRulesErrorBody]:
        """Connects an array of PricingRuleArns to a defined PricingPlan. The maximum number PricingRuleArn that can be
        associated in one call is 30.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/associate-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AssociatePricingRulesRequest | AssociatePricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociatePricingRulesOutput],
            error_mapper=associate_pricing_rules_error_mapper,
            request_options=request_options,
        )

    async def batch_associate_resources_to_custom_line_item(
        self,
        *,
        body: (
            BatchAssociateResourcesToCustomLineItemRequest | BatchAssociateResourcesToCustomLineItemRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateResourcesToCustomLineItemOutput, BatchAssociateResourcesToCustomLineItemErrorBody]:
        """Associates a batch of resources to a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/batch-associate-resources-to-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchAssociateResourcesToCustomLineItemRequest
                    | BatchAssociateResourcesToCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchAssociateResourcesToCustomLineItemOutput],
            error_mapper=batch_associate_resources_to_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_tax_registration(
        self,
        *,
        body: BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteTaxRegistrationResponse, BatchDeleteTaxRegistrationErrorBody]:
        """Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up
        to five accounts in one batch. This API operation can't be used to delete your tax registration in Brazil. Use
        the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchDeleteTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchDeleteTaxRegistrationRequest | BatchDeleteTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteTaxRegistrationResponse],
            error_mapper=batch_delete_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_resources_from_custom_line_item(
        self,
        *,
        body: (
            BatchDisassociateResourcesFromCustomLineItemRequest
            | BatchDisassociateResourcesFromCustomLineItemRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateResourcesFromCustomLineItemOutput, BatchDisassociateResourcesFromCustomLineItemErrorBody
    ]:
        """Disassociates a batch of resources from a percentage custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/batch-disassociate-resources-from-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BatchDisassociateResourcesFromCustomLineItemRequest
                    | BatchDisassociateResourcesFromCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDisassociateResourcesFromCustomLineItemOutput],
            error_mapper=batch_disassociate_resources_from_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def batch_get_invoice_profile(
        self,
        x_amz_target: XAmzTargetBatchGetInvoiceProfileOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetInvoiceProfileErrorBody]:
        """This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under
        the requester management account organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#BatchGetInvoiceProfile"),
            headers=[
                param[XAmzTargetBatchGetInvoiceProfileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_invoice_profile_error_mapper,
            request_options=request_options,
        )

    async def batch_get_tax_exemptions(
        self,
        *,
        body: BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetTaxExemptionsResponse, BatchGetTaxExemptionsErrorBody]:
        """Get the active tax exemptions for a given list of accounts. The IAM action is tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchGetTaxExemptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetTaxExemptionsRequest | BatchGetTaxExemptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetTaxExemptionsResponse],
            error_mapper=batch_get_tax_exemptions_error_mapper,
            request_options=request_options,
        )

    async def batch_put_tax_registration(
        self,
        *,
        body: BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutTaxRegistrationResponse, BatchPutTaxRegistrationErrorBody]:
        """Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax
        registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to
        delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document. Geo

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/BatchPutTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchPutTaxRegistrationRequest | BatchPutTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutTaxRegistrationResponse],
            error_mapper=batch_put_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def create_billing_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateBillingGroupRequest | CreateBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBillingGroupOutput, CreateBillingGroupErrorBody]:
        """Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based
        off of the predefined pricing plan computation.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-billing-group"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreateBillingGroupRequest | CreateBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBillingGroupOutput],
            error_mapper=create_billing_group_error_mapper,
            request_options=request_options,
        )

    async def create_custom_line_item(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomLineItemOutput, CreateCustomLineItemErrorBody]:
        """Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single
        billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-custom-line-item"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreateCustomLineItemRequest | CreateCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomLineItemOutput],
            error_mapper=create_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def create_pricing_plan(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingPlanRequest | CreatePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePricingPlanOutput, CreatePricingPlanErrorBody]:
        """Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-pricing-plan"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreatePricingPlanRequest | CreatePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePricingPlanOutput],
            error_mapper=create_pricing_plan_error_mapper,
            request_options=request_options,
        )

    async def create_pricing_rule(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: CreatePricingRuleRequest | CreatePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePricingRuleOutput, CreatePricingRuleErrorBody]:
        """Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/create-pricing-rule"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CreatePricingRuleRequest | CreatePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePricingRuleOutput],
            error_mapper=create_pricing_rule_error_mapper,
            request_options=request_options,
        )

    async def create_savings_plan(
        self,
        *,
        body: CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSavingsPlanResponse, CreateSavingsPlanErrorBody]:
        """Creates a Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/CreateSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSavingsPlanRequest | CreateSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSavingsPlanResponse],
            error_mapper=create_savings_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_billing_group(
        self,
        *,
        body: DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteBillingGroupOutput, DeleteBillingGroupErrorBody]:
        """Deletes a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-billing-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteBillingGroupRequest | DeleteBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteBillingGroupOutput],
            error_mapper=delete_billing_group_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_line_item(
        self,
        *,
        body: DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCustomLineItemOutput, DeleteCustomLineItemErrorBody]:
        """Deletes the custom line item identified by the given ARN in the current, or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-custom-line-item"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteCustomLineItemRequest | DeleteCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCustomLineItemOutput],
            error_mapper=delete_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def delete_pricing_plan(
        self,
        *,
        body: DeletePricingPlanRequest | DeletePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePricingPlanOutput, DeletePricingPlanErrorBody]:
        """Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete
        successfully.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-pricing-plan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePricingPlanRequest | DeletePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePricingPlanOutput],
            error_mapper=delete_pricing_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_pricing_rule(
        self,
        *,
        body: DeletePricingRuleRequest | DeletePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeletePricingRuleOutput, DeletePricingRuleErrorBody]:
        """Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/delete-pricing-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeletePricingRuleRequest | DeletePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePricingRuleOutput],
            error_mapper=delete_pricing_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_queued_savings_plan(
        self,
        *,
        body: DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueuedSavingsPlanErrorBody]:
        """Deletes the queued purchase for the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DeleteQueuedSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteQueuedSavingsPlanRequest | DeleteQueuedSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queued_savings_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_supplemental_tax_registration(
        self,
        *,
        body: DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSupplementalTaxRegistrationErrorBody]:
        """Deletes a supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/DeleteSupplementalTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DeleteSupplementalTaxRegistrationRequest | DeleteSupplementalTaxRegistrationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_supplemental_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def delete_tax_registration(
        self,
        *,
        body: DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTaxRegistrationErrorBody]:
        """Deletes tax registration for a single account. This API operation can't be used to delete your tax
        registration in Brazil. Use the Payment preferences page in the Billing and Cost Management console instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/DeleteTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTaxRegistrationRequest | DeleteTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_action_histories(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionHistoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionHistoriesErrorBody]:
        """Describes a budget action history detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionHistories"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionHistoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_action_histories_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_notifications_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetNotificationsForAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetNotificationsForAccountErrorBody]:
        """Lists the budget names and notifications that are associated with an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetNotificationsForAccount"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetNotificationsForAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_notifications_for_account_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_performance_history(
        self,
        x_amz_target: XAmzTargetDescribeBudgetPerformanceHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetPerformanceHistoryErrorBody]:
        """Describes the history for DAILY, MONTHLY, and QUARTERLY budgets. Budget history isn't available for ANNUAL
        budgets.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetPerformanceHistory"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetPerformanceHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_performance_history_error_mapper,
            request_options=request_options,
        )

    async def describe_savings_plan_rates(
        self,
        *,
        body: DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlanRatesResponse, DescribeSavingsPlanRatesErrorBody]:
        """Describes the rates for a specific, existing Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlanRates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlanRatesRequest | DescribeSavingsPlanRatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSavingsPlanRatesResponse],
            error_mapper=describe_savings_plan_rates_error_mapper,
            request_options=request_options,
        )

    async def describe_savings_plans(
        self,
        *,
        body: DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansResponse, DescribeSavingsPlansErrorBody]:
        """Describes the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlansRequest | DescribeSavingsPlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSavingsPlansResponse],
            error_mapper=describe_savings_plans_error_mapper,
            request_options=request_options,
        )

    async def describe_savings_plans_offering_rates(
        self,
        *,
        body: DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansOfferingRatesResponse, DescribeSavingsPlansOfferingRatesErrorBody]:
        """Describes the offering rates for Savings Plans you might want to purchase.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlansOfferingRates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DescribeSavingsPlansOfferingRatesRequest | DescribeSavingsPlansOfferingRatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSavingsPlansOfferingRatesResponse],
            error_mapper=describe_savings_plans_offering_rates_error_mapper,
            request_options=request_options,
        )

    async def describe_savings_plans_offerings(
        self,
        *,
        body: DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeSavingsPlansOfferingsResponse, DescribeSavingsPlansOfferingsErrorBody]:
        """Describes the offerings for the specified Savings Plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/DescribeSavingsPlansOfferings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DescribeSavingsPlansOfferingsRequest | DescribeSavingsPlansOfferingsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSavingsPlansOfferingsResponse],
            error_mapper=describe_savings_plans_offerings_error_mapper,
            request_options=request_options,
        )

    async def describe_services(
        self, x_amz_target: XAmzTargetDescribeServicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeServicesErrorBody]:
        """Returns the metadata for one service or a list of the metadata for all services. Use this without a service
        code to get the service codes for all services. Use it with a service code, such as AmazonEC2, to get
        information specific to that service, such as the attribute names available for that service. For example, some
        of the attribute names available for EC2 are volumeType, maxIopsVolume, operation, locationType, and
        instanceCapacity10xlarge.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#DescribeServices"),
            headers=[
                param[XAmzTargetDescribeServicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_services_error_mapper,
            request_options=request_options,
        )

    async def disassociate_accounts(
        self,
        *,
        body: DisassociateAccountsRequest | DisassociateAccountsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateAccountsOutput, DisassociateAccountsErrorBody]:
        """Removes the specified list of account IDs from the given billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/disassociate-accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociateAccountsRequest | DisassociateAccountsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateAccountsOutput],
            error_mapper=disassociate_accounts_error_mapper,
            request_options=request_options,
        )

    async def disassociate_pricing_rules(
        self,
        *,
        body: DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociatePricingRulesOutput, DisassociatePricingRulesErrorBody]:
        """Disassociates a list of pricing rules from a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/disassociate-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisassociatePricingRulesRequest | DisassociatePricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociatePricingRulesOutput],
            error_mapper=disassociate_pricing_rules_error_mapper,
            request_options=request_options,
        )

    async def get_account_activity(
        self,
        x_amz_target: XAmzTargetGetAccountActivityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountActivityErrorBody]:
        """Returns a specific activity record that is available to the customer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetAccountActivity"),
            headers=[
                param[XAmzTargetGetAccountActivityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_activity_error_mapper,
            request_options=request_options,
        )

    async def get_account_plan_state(
        self,
        x_amz_target: XAmzTargetGetAccountPlanStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountPlanStateErrorBody]:
        """This returns all of the information related to the state of the account plan related to Free Tier.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetAccountPlanState"),
            headers=[
                param[XAmzTargetGetAccountPlanStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_plan_state_error_mapper,
            request_options=request_options,
        )

    async def get_approximate_usage_records(
        self,
        x_amz_target: XAmzTargetGetApproximateUsageRecordsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApproximateUsageRecordsErrorBody]:
        """Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApproximateUsageRecords"),
            headers=[
                param[XAmzTargetGetApproximateUsageRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_approximate_usage_records_error_mapper,
            request_options=request_options,
        )

    async def get_attribute_values(
        self,
        x_amz_target: XAmzTargetGetAttributeValuesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAttributeValuesErrorBody]:
        """Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For
        a list of available attributes, see Offer File Definitions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetAttributeValues"),
            headers=[
                param[XAmzTargetGetAttributeValuesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_attribute_values_error_mapper,
            request_options=request_options,
        )

    async def get_billing_group_cost_report(
        self,
        *,
        body: GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBillingGroupCostReportOutput, GetBillingGroupCostReportErrorBody]:
        """Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro
        forma cost) by Amazon Web Services service for a specific billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/get-billing-group-cost-report"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBillingGroupCostReportRequest | GetBillingGroupCostReportRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBillingGroupCostReportOutput],
            error_mapper=get_billing_group_cost_report_error_mapper,
            request_options=request_options,
        )

    async def get_billing_preferences(
        self,
        x_amz_target: XAmzTargetGetBillingPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBillingPreferencesErrorBody]:
        """Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability:
        which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical
        record of sharing changes, and per-credit options.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetBillingPreferences"),
            headers=[
                param[XAmzTargetGetBillingPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_billing_preferences_error_mapper,
            request_options=request_options,
        )

    async def get_billing_transfer_preference(
        self,
        *,
        body: GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBillingTransferPreferenceOutput, GetBillingTransferPreferenceErrorBody]:
        """Retrieves the auto billing group creation preference for a billing transfer.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/get-billing-transfer-preference"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetBillingTransferPreferenceRequest | GetBillingTransferPreferenceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBillingTransferPreferenceOutput],
            error_mapper=get_billing_transfer_preference_error_mapper,
            request_options=request_options,
        )

    async def get_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetGetCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommitmentPurchaseAnalysisErrorBody]:
        """Retrieves a commitment purchase analysis result based on the AnalysisId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommitmentPurchaseAnalysis"),
            headers=[
                param[XAmzTargetGetCommitmentPurchaseAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_commitment_purchase_analysis_error_mapper,
            request_options=request_options,
        )

    async def get_contract_information(
        self,
        x_amz_target: XAmzTargetGetContractInformationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContractInformationErrorBody]:
        """Returns information about a specific private pricing contract, including its term (duration), eligible payer
        accounts, investment accounts, and legal entities. This operation is read-only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetContractInformation"),
            headers=[
                param[XAmzTargetGetContractInformationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_contract_information_error_mapper,
            request_options=request_options,
        )

    async def get_cost_and_usage_comparisons(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageComparisonsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageComparisonsErrorBody]:
        """Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you
        have enabled multi-year data at monthly granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsageComparisons"),
            headers=[
                param[XAmzTargetGetCostAndUsageComparisonsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_and_usage_comparisons_error_mapper,
            request_options=request_options,
        )

    async def get_cost_comparison_drivers(
        self,
        x_amz_target: XAmzTargetGetCostComparisonDriversOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostComparisonDriversErrorBody]:
        """Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage
        changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly
        granularity, you can go back up to 38 months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostComparisonDrivers"),
            headers=[
                param[XAmzTargetGetCostComparisonDriversOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_comparison_drivers_error_mapper,
            request_options=request_options,
        )

    async def get_credit_allocation_history(
        self,
        x_amz_target: XAmzTargetGetCreditAllocationHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCreditAllocationHistoryErrorBody]:
        """Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's
        bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports
        pagination and optional filtering to a single credit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetCreditAllocationHistory"
            ),
            headers=[
                param[XAmzTargetGetCreditAllocationHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_credit_allocation_history_error_mapper,
            request_options=request_options,
        )

    async def get_credits(
        self, x_amz_target: XAmzTargetGetCreditsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCreditsErrorBody]:
        """Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its
        identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled
        status. When the caller is the management account of a consolidated billing family and payerAccountFlag is true,
        the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by
        the account specified in accountId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetCredits"),
            headers=[
                param[XAmzTargetGetCreditsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_credits_error_mapper,
            request_options=request_options,
        )

    async def get_enterprise_support_charge_summary(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportChargeSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnterpriseSupportChargeSummaryErrorBody]:
        """Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support
        profile.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetEnterpriseSupportChargeSummary"
            ),
            headers=[
                param[XAmzTargetGetEnterpriseSupportChargeSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_enterprise_support_charge_summary_error_mapper,
            request_options=request_options,
        )

    async def get_enterprise_support_contract_details(
        self,
        x_amz_target: XAmzTargetGetEnterpriseSupportContractDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEnterpriseSupportContractDetailsErrorBody]:
        """Returns Enterprise Support contract details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#GetEnterpriseSupportContractDetails"
            ),
            headers=[
                param[XAmzTargetGetEnterpriseSupportContractDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_enterprise_support_contract_details_error_mapper,
            request_options=request_options,
        )

    async def get_execution(
        self, x_amz_target: XAmzTargetGetExecutionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExecutionErrorBody]:
        """Exports data based on the source data update.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetExecution"),
            headers=[
                param[XAmzTargetGetExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_execution_error_mapper,
            request_options=request_options,
        )

    async def get_free_tier_usage(
        self, x_amz_target: XAmzTargetGetFreeTierUsageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFreeTierUsageErrorBody]:
        """Returns a list of all Free Tier usage objects that match your filters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#GetFreeTierUsage"),
            headers=[
                param[XAmzTargetGetFreeTierUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_free_tier_usage_error_mapper,
            request_options=request_options,
        )

    async def get_invoice_pdf(
        self, x_amz_target: XAmzTargetGetInvoicePdfOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInvoicePdfErrorBody]:
        """Returns a URL to download the invoice document and supplemental documents associated with an invoice. The
        URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated
        invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated
        invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the
        invoicing:GetInvoicePDF policy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#GetInvoicePDF"),
            headers=[
                param[XAmzTargetGetInvoicePdfOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_invoice_pdf_error_mapper,
            request_options=request_options,
        )

    async def get_preferences(
        self, x_amz_target: XAmzTargetGetPreferencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPreferencesErrorBody]:
        """Returns a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented—estimated savings after
        discounts or estimated savings before discounts, for example.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#GetPreferences"),
            headers=[
                param[XAmzTargetGetPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_preferences_error_mapper,
            request_options=request_options,
        )

    async def get_price_list_file_url(
        self,
        x_amz_target: XAmzTargetGetPriceListFileUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPriceListFileUrlErrorBody]:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns the URL that you can retrieve your Price List file from. This URL is based on the PriceListArn and
        FileFormat that you retrieve from the ListPriceLists response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetPriceListFileUrl"),
            headers=[
                param[XAmzTargetGetPriceListFileUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_price_list_file_url_error_mapper,
            request_options=request_options,
        )

    async def get_products(
        self, x_amz_target: XAmzTargetGetProductsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProductsErrorBody]:
        """Returns a list of all products that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#GetProducts"),
            headers=[
                param[XAmzTargetGetProductsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_products_error_mapper,
            request_options=request_options,
        )

    async def get_reservation_coverage(
        self,
        x_amz_target: XAmzTargetGetReservationCoverageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationCoverageErrorBody]:
        """Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic
        Compute Cloud, Amazon ElastiCache, Amazon Relational Database Service, or Amazon Redshift usage is covered by a
        reservation. An organization's management account can see the coverage of the associated member accounts. This
        supports dimensions, cost categories, and nested expressions. For any time period, you can filter data about
        reservation usage by the following dimensions: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION INSTANCE_TYPE
        LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION SERVICE TAG TENANCY To determine valid values for a dimension,
        use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationCoverage"),
            headers=[
                param[XAmzTargetGetReservationCoverageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_reservation_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_reservation_utilization(
        self,
        x_amz_target: XAmzTargetGetReservationUtilizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationUtilizationErrorBody]:
        """Retrieves the reservation utilization for your account. Management account in an organization have access to
        member accounts. You can filter data by dimensions in a time period. You can use GetDimensionValues to determine
        the possible dimension values. Currently, you can group only by SUBSCRIPTION_ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationUtilization"),
            headers=[
                param[XAmzTargetGetReservationUtilizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_reservation_utilization_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self,
        x_amz_target: XAmzTargetGetResourcePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Returns the resource-based policy document attached to the resource in JSON format.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetResourcePolicy"),
            headers=[
                param[XAmzTargetGetResourcePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_savings_plan_purchase_recommendation_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlanPurchaseRecommendationDetailsErrorBody]:
        """Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that
        construct the cost, coverage, and utilization charts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlanPurchaseRecommendationDetails"),
            headers=[
                param[XAmzTargetGetSavingsPlanPurchaseRecommendationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_savings_plan_purchase_recommendation_details_error_mapper,
            request_options=request_options,
        )

    async def get_savings_plans_coverage(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansCoverageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansCoverageErrorBody]:
        """Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is
        covered by a Savings Plan. An organization’s management account can see the coverage of the associated member
        accounts. This supports dimensions, cost categories, and nested expressions. For any time period, you can filter
        data for Savings Plans usage with the following dimensions: LINKED_ACCOUNT REGION SERVICE INSTANCE_FAMILY To
        determine valid values for a dimension, use the GetDimensionValues operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansCoverage"),
            headers=[
                param[XAmzTargetGetSavingsPlansCoverageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_savings_plans_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_savings_plans_utilization(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansUtilizationErrorBody]:
        """Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly
        granularity. Management account in an organization have access to member accounts. You can use
        GetDimensionValues in SAVINGS_PLANS to determine the possible dimension values. You can't group by any dimension
        values for GetSavingsPlansUtilization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansUtilization"),
            headers=[
                param[XAmzTargetGetSavingsPlansUtilizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_savings_plans_utilization_error_mapper,
            request_options=request_options,
        )

    async def get_savings_plans_utilization_details(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansUtilizationDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansUtilizationDetailsErrorBody]:
        """Retrieves attribute data along with aggregate utilization and savings data for a given time period. This
        doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a
        single response similar to GetSavingsPlanUtilization, but you have the option to make multiple calls to
        GetSavingsPlanUtilizationDetails by providing individual dates. You can use GetDimensionValues in SAVINGS_PLANS
        to determine the possible dimension values. GetSavingsPlanUtilizationDetails internally groups data by
        SavingsPlansArn.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansUtilizationDetails"),
            headers=[
                param[XAmzTargetGetSavingsPlansUtilizationDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_savings_plans_utilization_details_error_mapper,
            request_options=request_options,
        )

    async def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTableErrorBody]:
        """Returns the metadata for the specified table and table properties. This includes the list of columns in the
        table schema, their data types, and column descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetTable"),
            headers=[
                param[XAmzTargetGetTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_table_error_mapper,
            request_options=request_options,
        )

    async def get_tax_exemption_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTaxExemptionTypesResponse, GetTaxExemptionTypesErrorBody]:
        """Get supported tax exemption types. The IAM action is tax:GetExemptions.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxExemptionTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaxExemptionTypesResponse],
            error_mapper=get_tax_exemption_types_error_mapper,
            request_options=request_options,
        )

    async def get_tax_inheritance(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTaxInheritanceResponse, GetTaxInheritanceErrorBody]:
        """The get account tax inheritance status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxInheritance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaxInheritanceResponse],
            error_mapper=get_tax_inheritance_error_mapper,
            request_options=request_options,
        )

    async def get_tax_registration(
        self,
        *,
        body: GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaxRegistrationResponse, GetTaxRegistrationErrorBody]:
        """Retrieves tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxRegistrationRequest | GetTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaxRegistrationResponse],
            error_mapper=get_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def get_tax_registration_document(
        self,
        *,
        body: GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaxRegistrationDocumentResponse, GetTaxRegistrationDocumentErrorBody]:
        """Downloads your tax documents to the Amazon S3 bucket that you specify in your request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/GetTaxRegistrationDocument"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxRegistrationDocumentRequest | GetTaxRegistrationDocumentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaxRegistrationDocumentResponse],
            error_mapper=get_tax_registration_document_error_mapper,
            request_options=request_options,
        )

    async def list_account_activities(
        self,
        x_amz_target: XAmzTargetListAccountActivitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountActivitiesErrorBody]:
        """Returns a list of activities that are available. This operation supports pagination and filtering by status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#ListAccountActivities"),
            headers=[
                param[XAmzTargetListAccountActivitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_activities_error_mapper,
            request_options=request_options,
        )

    async def list_account_associations(
        self,
        *,
        body: ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountAssociationsOutput, ListAccountAssociationsErrorBody]:
        """This is a paginated call to list linked accounts that are linked to the payer account for the specified time
        period. If no information is provided, the current billing period is used. The response will optionally include
        the billing group that's associated with the linked account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-account-associations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListAccountAssociationsRequest | ListAccountAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountAssociationsOutput],
            error_mapper=list_account_associations_error_mapper,
            request_options=request_options,
        )

    async def list_bill_estimate_commitments(
        self,
        x_amz_target: XAmzTargetListBillEstimateCommitmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateCommitmentsErrorBody]:
        """Lists the commitments associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateCommitments"
            ),
            headers=[
                param[XAmzTargetListBillEstimateCommitmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_estimate_commitments_error_mapper,
            request_options=request_options,
        )

    async def list_bill_estimate_input_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputCommitmentModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateInputCommitmentModificationsErrorBody]:
        """Lists the input commitment modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateInputCommitmentModifications"
            ),
            headers=[
                param[XAmzTargetListBillEstimateInputCommitmentModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_estimate_input_commitment_modifications_error_mapper,
            request_options=request_options,
        )

    async def list_bill_estimate_input_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillEstimateInputUsageModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateInputUsageModificationsErrorBody]:
        """Lists the input usage modifications associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateInputUsageModifications"
            ),
            headers=[
                param[XAmzTargetListBillEstimateInputUsageModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_estimate_input_usage_modifications_error_mapper,
            request_options=request_options,
        )

    async def list_bill_estimate_line_items(
        self,
        x_amz_target: XAmzTargetListBillEstimateLineItemsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimateLineItemsErrorBody]:
        """Lists the line items associated with a bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillEstimateLineItems"
            ),
            headers=[
                param[XAmzTargetListBillEstimateLineItemsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_estimate_line_items_error_mapper,
            request_options=request_options,
        )

    async def list_billing_group_cost_reports(
        self,
        *,
        body: ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupCostReportsOutput, ListBillingGroupCostReportsErrorBody]:
        """A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon
        Web Services charges based on the associated pricing plan of a billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-billing-group-cost-reports"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBillingGroupCostReportsRequest | ListBillingGroupCostReportsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBillingGroupCostReportsOutput],
            error_mapper=list_billing_group_cost_reports_error_mapper,
            request_options=request_options,
        )

    async def list_billing_groups(
        self,
        *,
        body: ListBillingGroupsRequest | ListBillingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupsOutput, ListBillingGroupsErrorBody]:
        """A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a
        billing group, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-billing-groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListBillingGroupsRequest | ListBillingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBillingGroupsOutput],
            error_mapper=list_billing_groups_error_mapper,
            request_options=request_options,
        )

    async def list_billing_view_segments(
        self,
        x_amz_target: XAmzTargetListBillingViewSegmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillingViewSegmentsErrorBody]:
        """Lists the segments of a billing view over a given time period. Each segment identifies the billing domain
        (PRO_FORMA or BILLABLE) and the account relationships that apply during its time range. If you don't provide an
        arn, the response includes segments for the caller's PRIMARY billing view. If a mid-period change occurs, the
        response includes multiple segments, each with its own time range. The response omits hidden segments, so the
        segments it returns might not cover the entire requested time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListBillingViewSegments"),
            headers=[
                param[XAmzTargetListBillingViewSegmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_billing_view_segments_error_mapper,
            request_options=request_options,
        )

    async def list_business_support_account_charges(
        self,
        x_amz_target: XAmzTargetListBusinessSupportAccountChargesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBusinessSupportAccountChargesErrorBody]:
        """Returns Business Support charges broken down at the linked account level for a given billing month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListBusinessSupportAccountCharges"
            ),
            headers=[
                param[XAmzTargetListBusinessSupportAccountChargesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_business_support_account_charges_error_mapper,
            request_options=request_options,
        )

    async def list_business_support_subscription_history(
        self,
        x_amz_target: XAmzTargetListBusinessSupportSubscriptionHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBusinessSupportSubscriptionHistoryErrorBody]:
        """Returns the history of Business Support subscription contracts across accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListBusinessSupportSubscriptionHistory"
            ),
            headers=[
                param[XAmzTargetListBusinessSupportSubscriptionHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_business_support_subscription_history_error_mapper,
            request_options=request_options,
        )

    async def list_commitment_purchase_analyses(
        self,
        x_amz_target: XAmzTargetListCommitmentPurchaseAnalysesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCommitmentPurchaseAnalysesErrorBody]:
        """Lists the commitment purchase analyses for your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCommitmentPurchaseAnalyses"),
            headers=[
                param[XAmzTargetListCommitmentPurchaseAnalysesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_commitment_purchase_analyses_error_mapper,
            request_options=request_options,
        )

    async def list_contractual_investment_summaries(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentSummariesErrorBody]:
        """Lists the investment summaries within a specific private pricing contract. This operation is read-only and
        paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestmentSummaries"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contractual_investment_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_contractual_investments(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentsErrorBody]:
        """Lists the investments within a specific investment summary. This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestments"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contractual_investments_error_mapper,
            request_options=request_options,
        )

    async def list_cost_allocation_tag_backfill_history(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagBackfillHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostAllocationTagBackfillHistoryErrorBody]:
        """Retrieves a list of your historical cost allocation tag backfill requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostAllocationTagBackfillHistory"),
            headers=[
                param[XAmzTargetListCostAllocationTagBackfillHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_cost_allocation_tag_backfill_history_error_mapper,
            request_options=request_options,
        )

    async def list_cost_category_resource_associations(
        self,
        x_amz_target: XAmzTargetListCostCategoryResourceAssociationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryResourceAssociationsErrorBody]:
        """Returns resource associations of all cost categories defined in the account. You have the option to use
        CostCategoryArn to get the association for a specific cost category. ListCostCategoryResourceAssociations
        supports pagination. The request can have a MaxResults range up to 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostCategoryResourceAssociations"),
            headers=[
                param[XAmzTargetListCostCategoryResourceAssociationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_cost_category_resource_associations_error_mapper,
            request_options=request_options,
        )

    async def list_custom_line_item_versions(
        self,
        *,
        body: ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomLineItemVersionsOutput, ListCustomLineItemVersionsErrorBody]:
        """A paginated call to get a list of all custom line item versions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-custom-line-item-versions"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCustomLineItemVersionsRequest | ListCustomLineItemVersionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomLineItemVersionsOutput],
            error_mapper=list_custom_line_item_versions_error_mapper,
            request_options=request_options,
        )

    async def list_custom_line_items(
        self,
        *,
        body: ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomLineItemsOutput, ListCustomLineItemsErrorBody]:
        """A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't
        provide a billing period, the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-custom-line-items"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListCustomLineItemsRequest | ListCustomLineItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomLineItemsOutput],
            error_mapper=list_custom_line_items_error_mapper,
            request_options=request_options,
        )

    async def list_efficiency_metrics(
        self,
        x_amz_target: XAmzTargetListEfficiencyMetricsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEfficiencyMetricsErrorBody]:
        """Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The
        metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and
        measures how effectively you're optimizing your Cloud resources. The operation supports both daily and monthly
        time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned
        as time-series data, enabling you to analyze trends in your cost optimization performance over the specified
        time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListEfficiencyMetrics"),
            headers=[
                param[XAmzTargetListEfficiencyMetricsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_efficiency_metrics_error_mapper,
            request_options=request_options,
        )

    async def list_enrollment_statuses(
        self,
        x_amz_target: XAmzTargetListEnrollmentStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEnrollmentStatusesErrorBody]:
        """Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled
        under the organization.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListEnrollmentStatuses"),
            headers=[
                param[XAmzTargetListEnrollmentStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_enrollment_statuses_error_mapper,
            request_options=request_options,
        )

    async def list_enterprise_support_linked_account_charges(
        self,
        x_amz_target: XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEnterpriseSupportLinkedAccountChargesErrorBody]:
        """Returns Support-eligible spend broken down at linked account level.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListEnterpriseSupportLinkedAccountCharges"
            ),
            headers=[
                param[XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_enterprise_support_linked_account_charges_error_mapper,
            request_options=request_options,
        )

    async def list_executions(
        self, x_amz_target: XAmzTargetListExecutionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExecutionsErrorBody]:
        """Lists the historical executions for the export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListExecutions"),
            headers=[
                param[XAmzTargetListExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_executions_error_mapper,
            request_options=request_options,
        )

    async def list_invoice_summaries(
        self,
        x_amz_target: XAmzTargetListInvoiceSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListInvoiceSummariesErrorBody]:
        """Retrieves your invoice details programmatically, without line item details.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListInvoiceSummaries"),
            headers=[
                param[XAmzTargetListInvoiceSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_invoice_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_price_lists(
        self, x_amz_target: XAmzTargetListPriceListsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPriceListsErrorBody]:
        """This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API
        is subject to the Beta Service Participation terms of the Amazon Web Services Service Terms (Section 1.10). This
        returns a list of Price List references that the requester if authorized to view, given a ServiceCode,
        CurrencyCode, and an EffectiveDate. Use without a RegionCode filter to list Price List references from all
        available Amazon Web Services Regions. Use with a RegionCode filter to get the Price List reference that's
        specific to a specific Amazon Web Services Region. You can use the PriceListArn from the response to get your
        preferred Price List files through the GetPriceListFileUrl API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_api_pricing_region_amazonaws_com("/#ListPriceLists"),
            headers=[
                param[XAmzTargetListPriceListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_price_lists_error_mapper,
            request_options=request_options,
        )

    async def list_pricing_plans(
        self,
        *,
        body: ListPricingPlansRequest | ListPricingPlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingPlansOutput, ListPricingPlansErrorBody]:
        """A paginated call to get pricing plans for the given billing period. If you don't provide a billing period,
        the current billing period is used.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-pricing-plans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPricingPlansRequest | ListPricingPlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPricingPlansOutput],
            error_mapper=list_pricing_plans_error_mapper,
            request_options=request_options,
        )

    async def list_pricing_plans_associated_with_pricing_rule(
        self,
        *,
        body: (
            ListPricingPlansAssociatedWithPricingRuleRequest
            | ListPricingPlansAssociatedWithPricingRuleRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingPlansAssociatedWithPricingRuleOutput, ListPricingPlansAssociatedWithPricingRuleErrorBody]:
        """A list of the pricing plans that are associated with a pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-pricing-plans-associated-with-pricing-rule"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListPricingPlansAssociatedWithPricingRuleRequest
                    | ListPricingPlansAssociatedWithPricingRuleRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPricingPlansAssociatedWithPricingRuleOutput],
            error_mapper=list_pricing_plans_associated_with_pricing_rule_error_mapper,
            request_options=request_options,
        )

    async def list_pricing_rules(
        self,
        *,
        body: ListPricingRulesRequest | ListPricingRulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingRulesOutput, ListPricingRulesErrorBody]:
        """Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/list-pricing-rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListPricingRulesRequest | ListPricingRulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPricingRulesOutput],
            error_mapper=list_pricing_rules_error_mapper,
            request_options=request_options,
        )

    async def list_pricing_rules_associated_to_pricing_plan(
        self,
        *,
        body: (
            ListPricingRulesAssociatedToPricingPlanRequest | ListPricingRulesAssociatedToPricingPlanRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPricingRulesAssociatedToPricingPlanOutput, ListPricingRulesAssociatedToPricingPlanErrorBody]:
        """Lists the pricing rules that are associated with a pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-pricing-rules-associated-to-pricing-plan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListPricingRulesAssociatedToPricingPlanRequest
                    | ListPricingRulesAssociatedToPricingPlanRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPricingRulesAssociatedToPricingPlanOutput],
            error_mapper=list_pricing_rules_associated_to_pricing_plan_error_mapper,
            request_options=request_options,
        )

    async def list_procurement_portal_suppliers(
        self,
        x_amz_target: XAmzTargetListProcurementPortalSuppliersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalSuppliersErrorBody]:
        """Returns the suppliers configured for a specified procurement portal, including supplier identifiers and
        associated metadata. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#ListProcurementPortalSuppliers"
            ),
            headers=[
                param[XAmzTargetListProcurementPortalSuppliersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_procurement_portal_suppliers_error_mapper,
            request_options=request_options,
        )

    async def list_procurement_portals(
        self,
        x_amz_target: XAmzTargetListProcurementPortalsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalsErrorBody]:
        """Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order
        retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the
        supported document and attachment types. For faster, more reliable responses, use pagination.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListProcurementPortals"),
            headers=[
                param[XAmzTargetListProcurementPortalsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_procurement_portals_error_mapper,
            request_options=request_options,
        )

    async def list_recommendation_summaries(
        self,
        x_amz_target: XAmzTargetListRecommendationSummariesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendationSummariesErrorBody]:
        """Returns a concise representation of savings estimates for resources. Also returns de-duped savings across
        different types of recommendations. The following filters are not supported for this API: recommendationIds,
        resourceArns, and resourceIds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListRecommendationSummaries"),
            headers=[
                param[XAmzTargetListRecommendationSummariesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_recommendation_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_recommended_actions(
        self,
        x_amz_target: XAmzTargetListRecommendedActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendedActionsErrorBody]:
        """Returns a list of recommended actions that match the filter criteria.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.denary("/#ListRecommendedActions"),
            headers=[
                param[XAmzTargetListRecommendedActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_recommended_actions_error_mapper,
            request_options=request_options,
        )

    async def list_resources_associated_to_custom_line_item(
        self,
        *,
        body: (
            ListResourcesAssociatedToCustomLineItemRequest | ListResourcesAssociatedToCustomLineItemRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourcesAssociatedToCustomLineItemOutput, ListResourcesAssociatedToCustomLineItemErrorBody]:
        """List the resources that are associated to a custom line item.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/list-resources-associated-to-custom-line-item"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ListResourcesAssociatedToCustomLineItemRequest
                    | ListResourcesAssociatedToCustomLineItemRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResourcesAssociatedToCustomLineItemOutput],
            error_mapper=list_resources_associated_to_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def list_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSavingsPlansPurchaseRecommendationGenerationErrorBody]:
        """Retrieves a list of your historical recommendation generations within the past 30 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSavingsPlansPurchaseRecommendationGeneration"),
            headers=[
                param[XAmzTargetListSavingsPlansPurchaseRecommendationGenerationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_savings_plans_purchase_recommendation_generation_error_mapper,
            request_options=request_options,
        )

    async def list_supplemental_tax_registrations(
        self,
        *,
        body: ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSupplementalTaxRegistrationsResponse, ListSupplementalTaxRegistrationsErrorBody]:
        """Retrieves supplemental tax registrations for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListSupplementalTaxRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListSupplementalTaxRegistrationsRequest | ListSupplementalTaxRegistrationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSupplementalTaxRegistrationsResponse],
            error_mapper=list_supplemental_tax_registrations_error_mapper,
            request_options=request_options,
        )

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """Lists all available tables in data exports.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    async def list_tax_exemptions(
        self,
        *,
        body: ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaxExemptionsResponse, ListTaxExemptionsErrorBody]:
        """Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is
        tax:GetExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListTaxExemptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTaxExemptionsRequest | ListTaxExemptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTaxExemptionsResponse],
            error_mapper=list_tax_exemptions_error_mapper,
            request_options=request_options,
        )

    async def list_tax_registrations(
        self,
        *,
        body: ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaxRegistrationsResponse, ListTaxRegistrationsErrorBody]:
        """Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to
        retrieve up to 100 accounts' tax registrations in one call (default 50).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/ListTaxRegistrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListTaxRegistrationsRequest | ListTaxRegistrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTaxRegistrationsResponse],
            error_mapper=list_tax_registrations_error_mapper,
            request_options=request_options,
        )

    async def provide_anomaly_feedback(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvideAnomalyFeedbackErrorBody]:
        """Modifies the feedback property of a given cost anomaly.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ProvideAnomalyFeedback"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=provide_anomaly_feedback_error_mapper,
            request_options=request_options,
        )

    async def put_supplemental_tax_registration(
        self,
        *,
        body: PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSupplementalTaxRegistrationResponse, PutSupplementalTaxRegistrationErrorBody]:
        """Stores supplemental tax registration for a single account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutSupplementalTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutSupplementalTaxRegistrationRequest | PutSupplementalTaxRegistrationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutSupplementalTaxRegistrationResponse],
            error_mapper=put_supplemental_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def put_tax_exemption(
        self,
        *,
        body: PutTaxExemptionRequest | PutTaxExemptionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutTaxExemptionResponse, PutTaxExemptionErrorBody]:
        """Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM
        action is tax:UpdateExemptions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxExemption"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTaxExemptionRequest | PutTaxExemptionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutTaxExemptionResponse],
            error_mapper=put_tax_exemption_error_mapper,
            request_options=request_options,
        )

    async def put_tax_inheritance(
        self,
        *,
        body: GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutTaxInheritanceErrorBody]:
        """The updated tax inheritance status.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxInheritance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetTaxInheritanceResponse | GetTaxInheritanceResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_tax_inheritance_error_mapper,
            request_options=request_options,
        )

    async def put_tax_registration(
        self,
        *,
        body: PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutTaxRegistrationResponse, PutTaxRegistrationErrorBody]:
        """Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll
        need to delete the pending TRN first. To call this API operation for specific countries, see the following
        country-specific requirements. Argentina RegistrationType valid values are CUIT (Clave Única de Identificación
        Tributaria) and CDI (Clave de Identificación). Bangladesh You must specify the tax registration certificate
        document in the taxRegistrationDocuments field of the VerificationDetails object. Brazil You must complete the
        tax registration process in the Payment preferences page in the Billing and Cost Management console. After your
        TRN and billing address are verified, you can call this API operation. For Amazon Web Services accounts created
        through Organizations, you can call this API operation when you don't have a billing address. Colombia You can
        provide a Registro Único Tributario (RUT) document in the verificationDetails field. If you provide the RUT
        document, you do not need to provide address and legal name. These will be populated based on your document.
        Georgia The valid personType values are Physical Person and Business. Indonesia PutTaxRegistration: The

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_tax_region_amazonaws_com("/PutTaxRegistration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutTaxRegistrationRequest | PutTaxRegistrationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutTaxRegistrationResponse],
            error_mapper=put_tax_registration_error_mapper,
            request_options=request_options,
        )

    async def redeem_credits(
        self, x_amz_target: XAmzTargetRedeemCreditsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RedeemCreditsErrorBody]:
        """Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new
        credit is added to the account's credit ledger with the amount, validity period, and applicable products defined
        by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit
        application order.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#RedeemCredits"),
            headers=[
                param[XAmzTargetRedeemCreditsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=redeem_credits_error_mapper,
            request_options=request_options,
        )

    async def return_savings_plan(
        self,
        *,
        body: ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReturnSavingsPlanResponse, ReturnSavingsPlanErrorBody]:
        """Returns the specified Savings Plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/ReturnSavingsPlan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReturnSavingsPlanRequest | ReturnSavingsPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReturnSavingsPlanResponse],
            error_mapper=return_savings_plan_error_mapper,
            request_options=request_options,
        )

    async def send_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetSendProcurementPortalValidationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendProcurementPortalValidationErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Sends a validation request for a procurement portal preference. This
        operation initiates the validation process by issuing a validation code that confirms ownership and connectivity
        of the configured procurement portal endpoint. Use VerifyProcurementPortalValidation to submit the received code
        and complete validation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#SendProcurementPortalValidation"
            ),
            headers=[
                param[XAmzTargetSendProcurementPortalValidationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=send_procurement_portal_validation_error_mapper,
            request_options=request_options,
        )

    async def start_commitment_purchase_analysis(
        self,
        x_amz_target: XAmzTargetStartCommitmentPurchaseAnalysisOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCommitmentPurchaseAnalysisErrorBody]:
        """Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This
        enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCommitmentPurchaseAnalysis"),
            headers=[
                param[XAmzTargetStartCommitmentPurchaseAnalysisOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_commitment_purchase_analysis_error_mapper,
            request_options=request_options,
        )

    async def start_cost_allocation_tag_backfill(
        self,
        x_amz_target: XAmzTargetStartCostAllocationTagBackfillOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartCostAllocationTagBackfillErrorBody]:
        """Request a cost allocation tag backfill. This will backfill the activation status (either active or inactive)
        for all tag keys from para:BackfillFrom up to the time this request is made. You can request a backfill once
        every 24 hours.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartCostAllocationTagBackfill"),
            headers=[
                param[XAmzTargetStartCostAllocationTagBackfillOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_cost_allocation_tag_backfill_error_mapper,
            request_options=request_options,
        )

    async def start_savings_plans_purchase_recommendation_generation(
        self,
        x_amz_target: XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartSavingsPlansPurchaseRecommendationGenerationErrorBody]:
        """Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings
        Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You
        can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.
        StartSavingsPlansPurchaseRecommendationGeneration has no request syntax because no input parameters are needed
        to support this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartSavingsPlansPurchaseRecommendationGeneration"),
            headers=[
                param[XAmzTargetStartSavingsPlansPurchaseRecommendationGenerationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_savings_plans_purchase_recommendation_generation_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceAwsCostExplorerServiceOperationsApiErrorBody]:
        """An API operation for adding one or more tags (key-value pairs) to a resource. You can use the TagResource
        operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is
        appended to the list of tags associated with the resource. If you specify a tag key that is already associated
        with the resource, the new tag value you specify replaces the previous value for that tag. Although the maximum
        number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_aws_cost_explorer_service_operations_api_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsCostExplorerServiceOperationsApiVariantRkfzfuErrorBody]:
        """Adds the specified tags to the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/TagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_cost_explorer_service_operations_api_variant_rkfzfu_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_aws_cost_explorer_service_operations_api(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceAwsCostExplorerServiceOperationsApiErrorBody]:
        """Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_aws_cost_explorer_service_operations_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAwsCostExplorerServiceOperationsApiVariantEinmklErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.server_savingsplans_region_amazonaws_com("/UntagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_aws_cost_explorer_service_operations_api_variant_einmkl_error_mapper,
            request_options=request_options,
        )

    async def update_billing_group(
        self,
        *,
        body: UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingGroupOutput, UpdateBillingGroupErrorBody]:
        """This updates an existing billing group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-billing-group"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateBillingGroupRequest | UpdateBillingGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBillingGroupOutput],
            error_mapper=update_billing_group_error_mapper,
            request_options=request_options,
        )

    async def update_billing_preferences(
        self,
        x_amz_target: XAmzTargetUpdateBillingPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBillingPreferencesErrorBody]:
        """Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and
        has its own set of supported keys. The action sets the value for each provided key; keys not present in the
        request are unchanged. Sharing keys (RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING, and sharing keys under
        CREDIT_PREFERENCE_OPTIONS) may only be set by the management account of a consolidated billing family. The
        credit/{creditId}/status key may be set by member accounts for credits they own, or by the management account
        for any credit in the family.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#UpdateBillingPreferences"),
            headers=[
                param[XAmzTargetUpdateBillingPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_billing_preferences_error_mapper,
            request_options=request_options,
        )

    async def update_billing_transfer_preference(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingTransferPreferenceOutput, UpdateBillingTransferPreferenceErrorBody]:
        """Sets the auto billing group creation preference for a billing transfer. When the preference is enabled,
        Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the
        pricing plan that you specify, for each account that transfers its bill to the bill source account of this
        billing transfer. The preference applies only to billing groups that are created after you enable it. Enabling
        the preference requires the iam:CreateServiceLinkedRole permission. While a pricing plan is specified in an
        enabled preference, you can't delete that pricing plan.

        Args:
            x_amzn_client_token: A unique, case-sensitive identifier that you specify to ensure idempotency of the
                request. Idempotency ensures that an API request completes no more than one time. With an idempotent
                request, if the original request completes successfully, any subsequent retries complete successfully
                without performing any further actions.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api(
                "/update-billing-transfer-preference"
            ),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[UpdateBillingTransferPreferenceRequest | UpdateBillingTransferPreferenceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBillingTransferPreferenceOutput],
            error_mapper=update_billing_transfer_preference_error_mapper,
            request_options=request_options,
        )

    async def update_cost_allocation_tags_status(
        self,
        x_amz_target: XAmzTargetUpdateCostAllocationTagsStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCostAllocationTagsStatusErrorBody]:
        """Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's
        updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't have any effect on
        the tag status (for example, activating the active tag).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCostAllocationTagsStatus"),
            headers=[
                param[XAmzTargetUpdateCostAllocationTagsStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cost_allocation_tags_status_error_mapper,
            request_options=request_options,
        )

    async def update_custom_line_item(
        self,
        *,
        body: UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomLineItemOutput, UpdateCustomLineItemErrorBody]:
        """Update an existing custom line item in the current or previous billing period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-custom-line-item"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateCustomLineItemRequest | UpdateCustomLineItemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCustomLineItemOutput],
            error_mapper=update_custom_line_item_error_mapper,
            request_options=request_options,
        )

    async def update_enrollment_status(
        self,
        x_amz_target: XAmzTargetUpdateEnrollmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnrollmentStatusErrorBody]:
        """Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service. If the
        account is a management account of an organization, this action can also be used to enroll member accounts of
        the organization. You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its
        recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your
        account to access its data.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#UpdateEnrollmentStatus"),
            headers=[
                param[XAmzTargetUpdateEnrollmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_enrollment_status_error_mapper,
            request_options=request_options,
        )

    async def update_preferences(
        self,
        x_amz_target: XAmzTargetUpdatePreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePreferencesErrorBody]:
        """Updates a set of preferences for an account in order to add account-specific preferences into the service.
        These preferences impact how the savings associated with recommendations are presented.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#UpdatePreferences"),
            headers=[
                param[XAmzTargetUpdatePreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_preferences_error_mapper,
            request_options=request_options,
        )

    async def update_pricing_plan(
        self,
        *,
        body: UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePricingPlanOutput, UpdatePricingPlanErrorBody]:
        """This updates an existing pricing plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-pricing-plan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePricingPlanRequest | UpdatePricingPlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePricingPlanOutput],
            error_mapper=update_pricing_plan_error_mapper,
            request_options=request_options,
        )

    async def update_pricing_rule(
        self,
        *,
        body: UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePricingRuleOutput, UpdatePricingRuleErrorBody]:
        """Updates an existing pricing rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/update-pricing-rule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdatePricingRuleRequest | UpdatePricingRuleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePricingRuleOutput],
            error_mapper=update_pricing_rule_error_mapper,
            request_options=request_options,
        )

    async def update_procurement_portal_preference_status(
        self,
        x_amz_target: XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProcurementPortalPreferenceStatusErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates the status of a procurement portal preference, including the
        activation state of e-invoice delivery and purchase order retrieval features.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#UpdateProcurementPortalPreferenceStatus"
            ),
            headers=[
                param[XAmzTargetUpdateProcurementPortalPreferenceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_procurement_portal_preference_status_error_mapper,
            request_options=request_options,
        )

    async def upgrade_account_plan(
        self,
        x_amz_target: XAmzTargetUpgradeAccountPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpgradeAccountPlanErrorBody]:
        """The account plan type for the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/#UpgradeAccountPlan"),
            headers=[
                param[XAmzTargetUpgradeAccountPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=upgrade_account_plan_error_mapper,
            request_options=request_options,
        )

    async def verify_procurement_portal_validation(
        self,
        x_amz_target: XAmzTargetVerifyProcurementPortalValidationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifyProcurementPortalValidationErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Submits a validation code to complete the validation of a procurement portal
        preference. Use this operation after calling SendProcurementPortalValidation to confirm ownership and
        connectivity of the configured procurement portal endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#VerifyProcurementPortalValidation"
            ),
            headers=[
                param[XAmzTargetVerifyProcurementPortalValidationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_procurement_portal_validation_error_mapper,
            request_options=request_options,
        )
