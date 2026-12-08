from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_pricing_plans_filter import ListPricingPlansFilter, ListPricingPlansFilterDict


class ListPricingPlansRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period to get pricing plan."""

    filters: Optional[ListPricingPlansFilter] = Field(default=UNSET, alias="Filters")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of pricing plans to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent call to get pricing plans."""


class ListPricingPlansRequestDict(TypedDict):
    billing_period: NotRequired[str]
    filters: NotRequired[ListPricingPlansFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
