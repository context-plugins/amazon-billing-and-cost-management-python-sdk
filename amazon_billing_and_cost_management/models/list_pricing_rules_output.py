from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pricing_rule_list_element import PricingRuleListElement, PricingRuleListElementDict


class ListPricingRulesOutput(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The billing period for which the described pricing rules are applicable."""

    pricing_rules: Optional[list[PricingRuleListElement]] = Field(default=UNSET, alias="PricingRules")
    """A list containing the described pricing rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get pricing rules."""


class ListPricingRulesOutputDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_rules: NotRequired[list[PricingRuleListElementDict]]
    next_token: NotRequired[str]
