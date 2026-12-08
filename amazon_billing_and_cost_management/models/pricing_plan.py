from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pricing_plan_tier import PricingPlanTier, PricingPlanTierDict


class PricingPlan(SdkBaseModel):
    pricing_plan_id: Optional[str] = Field(default=UNSET, alias="pricingPlanId")
    """The unique identifier for the pricing plan."""

    name: Optional[str] = UNSET
    """The name of the pricing plan."""

    description: Optional[str] = UNSET
    """A description of the pricing plan."""

    start_date: Optional[str] = Field(default=UNSET, alias="startDate")
    """The start date of the pricing plan."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The end date of the pricing plan."""

    plan_discount_percent: Optional[str] = Field(default=UNSET, alias="planDiscountPercent")
    """The discount percentage applied by this pricing plan."""

    discount_applies_to_minimum_charge: Optional[bool] = Field(default=UNSET, alias="discountAppliesToMinimumCharge")
    """Whether the discount applies to the minimum Support charge."""

    minimum_charge: Optional[str] = Field(default=UNSET, alias="minimumCharge")
    """The minimum Support charge amount for this pricing plan."""

    tiered: Optional[str] = UNSET
    """Whether the pricing plan uses tiered pricing."""

    tiers: list[PricingPlanTier]
    """The pricing tiers within this plan."""


class PricingPlanDict(TypedDict):
    pricing_plan_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    start_date: NotRequired[str]
    end_date: NotRequired[str]
    plan_discount_percent: NotRequired[str]
    discount_applies_to_minimum_charge: NotRequired[bool]
    minimum_charge: NotRequired[str]
    tiered: NotRequired[str]
    tiers: list[PricingPlanTierDict]
