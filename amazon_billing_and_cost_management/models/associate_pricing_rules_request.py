from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociatePricingRulesRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The PricingPlanArn that the PricingRuleArns are associated with."""

    pricing_rule_arns: list[str] = Field(alias="PricingRuleArns")
    """The PricingRuleArns that are associated with the Pricing Plan."""


class AssociatePricingRulesRequestDict(TypedDict):
    arn: str
    pricing_rule_arns: list[str]
