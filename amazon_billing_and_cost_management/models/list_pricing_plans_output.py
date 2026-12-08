from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pricing_plan_list_element import PricingPlanListElement, PricingPlanListElementDict


class ListPricingPlansOutput(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The billing period for which the described pricing plans are applicable."""

    pricing_plans: Optional[list[PricingPlanListElement]] = Field(default=UNSET, alias="PricingPlans")
    """A list of PricingPlanListElement retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get pricing plans."""


class ListPricingPlansOutputDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_plans: NotRequired[list[PricingPlanListElementDict]]
    next_token: NotRequired[str]
