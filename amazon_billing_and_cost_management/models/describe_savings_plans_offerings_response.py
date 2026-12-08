from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plan_offering import SavingsPlanOffering, SavingsPlanOfferingDict


class DescribeSavingsPlansOfferingsResponse(SdkBaseModel):
    search_results: Optional[list[SavingsPlanOffering]] = Field(default=UNSET, alias="searchResults")
    """Information about the Savings Plans offerings."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSavingsPlansOfferingsResponseDict(TypedDict):
    search_results: NotRequired[list[SavingsPlanOfferingDict]]
    next_token: NotRequired[str]
