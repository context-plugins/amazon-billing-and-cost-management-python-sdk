from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plan_rate import SavingsPlanRate, SavingsPlanRateDict


class DescribeSavingsPlanRatesResponse(SdkBaseModel):
    savings_plan_id: Optional[str] = Field(default=UNSET, alias="savingsPlanId")
    """The ID of the Savings Plan."""

    search_results: Optional[list[SavingsPlanRate]] = Field(default=UNSET, alias="searchResults")
    """Information about the Savings Plan rates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSavingsPlanRatesResponseDict(TypedDict):
    savings_plan_id: NotRequired[str]
    search_results: NotRequired[list[SavingsPlanRateDict]]
    next_token: NotRequired[str]
