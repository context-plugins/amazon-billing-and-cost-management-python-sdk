from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingRulesAssociatedToPricingPlanOutput(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The billing period for which the pricing rule associations are listed."""

    pricing_plan_arn: Optional[str] = Field(default=UNSET, alias="PricingPlanArn")
    """The Amazon Resource Name (ARN) of the pricing plan for which associations are listed."""

    pricing_rule_arns: Optional[list[str]] = Field(default=UNSET, alias="PricingRuleArns")
    """A list containing pricing rules that are associated with the requested pricing plan."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to be used on subsequent calls."""


class ListPricingRulesAssociatedToPricingPlanOutputDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_plan_arn: NotRequired[str]
    pricing_rule_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
