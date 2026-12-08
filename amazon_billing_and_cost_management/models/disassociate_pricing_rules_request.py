from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociatePricingRulesRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The pricing plan Amazon Resource Name (ARN) to disassociate pricing rules from."""

    pricing_rule_arns: list[str] = Field(alias="PricingRuleArns")
    """A list containing the Amazon Resource Name (ARN) of the pricing rules that will be disassociated."""


class DisassociatePricingRulesRequestDict(TypedDict):
    arn: str
    pricing_rule_arns: list[str]
