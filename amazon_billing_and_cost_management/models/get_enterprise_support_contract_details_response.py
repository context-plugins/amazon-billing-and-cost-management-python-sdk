from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_charge import AdditionalCharge, AdditionalChargeDict
from .charge_account import ChargeAccount, ChargeAccountDict
from .contract_account import ContractAccount, ContractAccountDict
from .pricing_plan import PricingPlan, PricingPlanDict


class GetEnterpriseSupportContractDetailsResponse(SdkBaseModel):
    is_contract_active: Optional[bool] = Field(default=UNSET, alias="isContractActive")
    """When true, the Enterprise Support contract is active. When false, the Enterprise Support Contract is inactive."""

    support_allocation_method: str = Field(alias="supportAllocationMethod")
    """The method used to distribute the total Support charge amount across each account in the Support profile. Valid
    values: Proportional, Fixed_Percentage. Proportional means support charges are distributed to each account in
    proportion to its eligible Spend. Fixed_Percentage means support charges are distributed across accounts according
    to pre-configured percentages from the contract."""

    support_reserved_instance_amortization_start_date: Optional[str] = Field(
        default=UNSET, alias="supportReservedInstanceAmortizationStartDate"
    )
    """When supportReservedInstanceTreatmentMethod = AmortizedCustom, only amortized fees for Reserved Instances
    purchased on or after this date are included in the calculation. This field is Null for all other treatment
    methods."""

    support_reserved_instance_treatment_method: Optional[str] = Field(
        default=UNSET, alias="supportReservedInstanceTreatmentMethod"
    )
    """The method used to include Reserved Instance (RI) fees in the Enterprise Support charge calculation. Valid
    values: None (RI fees excluded from Support-eligible spend), Upfront (full upfront RI fees included in month of
    purchase), Amortized (RI fees spread over commitment term for RIs purchased on or after Support subscription start
    date), AmortizedCustom (same as Amortized but only for RIs purchased on or after a specified custom start date),
    AmortizedAll (RI fees amortized for all active RIs including those purchased before Support subscription
    started)."""

    support_savings_plans_amortization_start_date: Optional[str] = Field(
        default=UNSET, alias="supportSavingsPlansAmortizationStartDate"
    )
    """This is applicable when supportSavingsPlansTreatmentMethod = Amortized and is Null for all other methods. It
    shows the start date from which Savings Plan fees are included in Support Eligible Spend."""

    support_savings_plans_treatment_method: Optional[str] = Field(
        default=UNSET, alias="supportSavingsPlansTreatmentMethod"
    )
    """The method used to include Savings Plans fees in Enterprise Support charge calculations. Valid values: None
    (Savings Plan fees excluded from Support-eligible spend), Upfront (full upfront Savings Plan fees included in month
    of purchase), Amortized (Savings Plan fees spread over commitment term for Savings Plans purchased on or after
    Support subscription start date), AmortizedCustom (same as Amortized but only for Savings Plans purchased on or
    after a specified custom start date), AmortizedAll (Savings Plan fees amortized for all active Savings Plans
    including those purchased before Support sub"""

    support_prorate_start_date: Optional[str] = Field(default=UNSET, alias="supportProrateStartDate")
    """The start date for accounts subscribed or unsubscribed to Support billing during the billing month."""

    contract_payer_account_ids: list[ContractAccount] = Field(alias="contractPayerAccountIds")
    """The list of accounts covered by the Enterprise Support contract."""

    charged_payer_account_ids: list[ChargeAccount] = Field(alias="chargedPayerAccountIds")
    """The list of payer accounts and their charge allocation percentages."""

    additional_support_charge: Optional[list[AdditionalCharge]] = Field(default=UNSET, alias="additionalSupportCharge")
    """Any Additional support charges applied to the contract."""

    additional_support_eligible_usage_spend: Optional[list[AdditionalCharge]] = Field(
        default=UNSET, alias="additionalSupportEligibleUsageSpend"
    )
    """Any Additional support-eligible usage spend charges."""

    pricing_plans: list[PricingPlan] = Field(alias="pricingPlans")
    """The pricing plans associated with this Enterprise Support contract."""


class GetEnterpriseSupportContractDetailsResponseDict(TypedDict):
    is_contract_active: NotRequired[bool]
    support_allocation_method: str
    support_reserved_instance_amortization_start_date: NotRequired[str]
    support_reserved_instance_treatment_method: NotRequired[str]
    support_savings_plans_amortization_start_date: NotRequired[str]
    support_savings_plans_treatment_method: NotRequired[str]
    support_prorate_start_date: NotRequired[str]
    contract_payer_account_ids: list[ContractAccountDict]
    charged_payer_account_ids: list[ChargeAccountDict]
    additional_support_charge: NotRequired[list[AdditionalChargeDict]]
    additional_support_eligible_usage_spend: NotRequired[list[AdditionalChargeDict]]
    pricing_plans: list[PricingPlanDict]
