from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plan_rate_filter import SavingsPlanRateFilter, SavingsPlanRateFilterDict


class DescribeSavingsPlanRatesRequest(SdkBaseModel):
    savings_plan_id: str = Field(alias="savingsPlanId")
    """The ID of the Savings Plan."""

    filters: Optional[list[SavingsPlanRateFilter]] = UNSET
    """The filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return with a single call. To retrieve additional results, make another call
    with the returned token value."""


class DescribeSavingsPlanRatesRequestDict(TypedDict):
    savings_plan_id: str
    filters: NotRequired[list[SavingsPlanRateFilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
