from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPricingPlansAssociatedWithPricingRuleRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The pricing plan billing period for which associations will be listed."""

    pricing_rule_arn: str = Field(alias="PricingRuleArn")
    """The pricing rule Amazon Resource Name (ARN) for which associations will be listed."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The optional maximum number of pricing rule associations to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The optional pagination token returned by a previous call."""


class ListPricingPlansAssociatedWithPricingRuleRequestDict(TypedDict):
    billing_period: NotRequired[str]
    pricing_rule_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
