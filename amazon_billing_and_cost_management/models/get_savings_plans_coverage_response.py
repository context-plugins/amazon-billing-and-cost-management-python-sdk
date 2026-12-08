from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_coverage import SavingsPlansCoverage, SavingsPlansCoverageDict


class GetSavingsPlansCoverageResponse(SdkBaseModel):
    savings_plans_coverages: list[SavingsPlansCoverage] = Field(alias="SavingsPlansCoverages")
    """The amount of spend that your Savings Plans covered."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetSavingsPlansCoverageResponseDict(TypedDict):
    savings_plans_coverages: list[SavingsPlansCoverageDict]
    next_token: NotRequired[str]
