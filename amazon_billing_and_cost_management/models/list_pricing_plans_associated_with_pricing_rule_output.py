from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingPlansAssociatedWithPricingRuleOutput(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The pricing plan billing period for which associations will be listed."""

    pricing_rule_arn: Optional[str] = Field(default=UNSET, alias="PricingRuleArn")
    """The pricing rule Amazon Resource Name (ARN) for which associations will be listed."""

    pricing_plan_arns: Optional[list[str]] = Field(default=UNSET, alias="PricingPlanArns")
    """The list containing pricing plans that are associated with the requested pricing rule."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to be used on subsequent calls."""


class ListPricingPlansAssociatedWithPricingRuleOutputDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_rule_arn: NotRequired[str]
    pricing_plan_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
