from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_pricing_rules_filter import ListPricingRulesFilter, ListPricingRulesFilterDict


class ListPricingRulesRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period to get the pricing plan."""

    filters: Optional[ListPricingRulesFilter] = Field(default=UNSET, alias="Filters")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of pricing rules to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent call to get pricing rules."""


class ListPricingRulesRequestDict(TypedDict):
    billing_period: NotRequired[str]
    filters: NotRequired[ListPricingRulesFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
