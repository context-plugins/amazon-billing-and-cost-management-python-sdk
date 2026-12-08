from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingRulesAssociatedToPricingPlanRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The billing period for which the pricing rule associations are to be listed."""

    pricing_plan_arn: str = Field(alias="PricingPlanArn")
    """The Amazon Resource Name (ARN) of the pricing plan for which associations are to be listed."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The optional maximum number of pricing rule associations to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The optional pagination token returned by a previous call."""


class ListPricingRulesAssociatedToPricingPlanRequestDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_plan_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
