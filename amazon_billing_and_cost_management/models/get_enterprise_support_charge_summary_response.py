from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pricing_plan import PricingPlan, PricingPlanDict


class GetEnterpriseSupportChargeSummaryResponse(SdkBaseModel):
    payer_account_id: str = Field(alias="payerAccountId")
    """The payer account ID that is authorized to view Enterprise Support data for all accounts in its Support
    profile."""

    billing_month: str = Field(alias="billingMonth")
    """The billing month in YYYY-MM format. This must be a month in the past."""

    billing_period_start_date: str = Field(alias="billingPeriodStartDate")
    """The start date of the billing period."""

    billing_period_end_date: str = Field(alias="billingPeriodEndDate")
    """The end date of the billing period."""

    is_estimated: bool = Field(alias="isEstimated")
    """Specifies whether the Support charge amount is estimated. When false, the charge amount is finalized."""

    bill_date: str = Field(alias="billDate")
    """The date the bill was generated."""

    support_charge: str = Field(alias="supportCharge")
    """The Support charge amount for the account."""

    total_support_charge: str = Field(alias="totalSupportCharge")
    """The total Support charge amount for all accounts in the Support profile."""

    support_discount: str = Field(alias="supportDiscount")
    """The support discount amount."""

    total_support_eligible_spend: str = Field(alias="totalSupportEligibleSpend")
    """The total Support-eligible Spend from all accounts in the Support profile. This includes eligible spend from
    usage of Amazon Web Services, Reserved Instances, and Savings Plans."""

    total_support_eligible_usage_spend: str = Field(alias="totalSupportEligibleUsageSpend")
    """The total Support-eligible spend from usage of Amazon Web Services from all accounts in the Support profile."""

    total_support_eligible_reserved_instance_spend: str = Field(alias="totalSupportEligibleReservedInstanceSpend")
    """The total Support-eligible Reserved Instance spend from all accounts in the Support profile."""

    total_support_eligible_savings_plan_spend: str = Field(alias="totalSupportEligibleSavingsPlanSpend")
    """The total Support-eligible Savings Plan spend from all accounts in the Support profile."""

    support_charge_percentage: str = Field(alias="supportChargePercentage")
    """The percentage applied to the total Support-eligible spend to calculate the total Support charge across all
    accounts in the Support profile."""

    support_effective_pricing_plan: PricingPlan = Field(alias="supportEffectivePricingPlan")


class GetEnterpriseSupportChargeSummaryResponseDict(TypedDict):
    payer_account_id: str
    billing_month: str
    billing_period_start_date: str
    billing_period_end_date: str
    is_estimated: bool
    bill_date: str
    support_charge: str
    total_support_charge: str
    support_discount: str
    total_support_eligible_spend: str
    total_support_eligible_usage_spend: str
    total_support_eligible_reserved_instance_spend: str
    total_support_eligible_savings_plan_spend: str
    support_charge_percentage: str
    support_effective_pricing_plan: PricingPlanDict
