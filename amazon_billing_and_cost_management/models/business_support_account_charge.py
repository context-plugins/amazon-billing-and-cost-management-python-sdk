from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .business_support_discount import BusinessSupportDiscount, BusinessSupportDiscountDict
from .business_support_service_spend import BusinessSupportServiceSpend, BusinessSupportServiceSpendDict
from .business_support_tier_charge import BusinessSupportTierCharge, BusinessSupportTierChargeDict


class BusinessSupportAccountCharge(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The linked account ID."""

    support_plan_name: str = Field(alias="supportPlanName")
    """The Support plan name for this account. Valid values: AWSSupportBusiness (Business Support plan),
    AWSSupportDeveloper (Developer Support plan), AWSSupportEssential (Basic Support plan)."""

    total_charge: str = Field(alias="totalCharge")
    """The total Business Support charge amount for this account in the billing month."""

    total_usage_basis: str = Field(alias="totalUsageBasis")
    """The total Support-eligible spend used as the basis for calculating the Business Support charge for this
    account."""

    tier_charges: Optional[list[BusinessSupportTierCharge]] = Field(default=UNSET, alias="tierCharges")
    """The tier-level charges that make up the total Business Support charge for this account. Each tier represents a
    spend range with its own rate."""

    support_discount: Optional[BusinessSupportDiscount] = Field(default=UNSET, alias="supportDiscount")
    support_eligible_spend_by_service: Optional[list[BusinessSupportServiceSpend]] = Field(
        default=UNSET, alias="supportEligibleSpendByService"
    )
    """The Support-eligible spend broken down by contributing service for this account."""


class BusinessSupportAccountChargeDict(TypedDict):
    account_id: str
    support_plan_name: str
    total_charge: str
    total_usage_basis: str
    tier_charges: NotRequired[list[BusinessSupportTierChargeDict]]
    support_discount: NotRequired[BusinessSupportDiscountDict]
    support_eligible_spend_by_service: NotRequired[list[BusinessSupportServiceSpendDict]]
