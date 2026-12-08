from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plan_offering_rate import SavingsPlanOfferingRate, SavingsPlanOfferingRateDict


class DescribeSavingsPlansOfferingRatesResponse(SdkBaseModel):
    search_results: Optional[list[SavingsPlanOfferingRate]] = Field(default=UNSET, alias="searchResults")
    """Information about the Savings Plans offering rates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSavingsPlansOfferingRatesResponseDict(TypedDict):
    search_results: NotRequired[list[SavingsPlanOfferingRateDict]]
    next_token: NotRequired[str]
