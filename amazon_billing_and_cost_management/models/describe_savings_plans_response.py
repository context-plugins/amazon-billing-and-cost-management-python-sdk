from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plan import SavingsPlan, SavingsPlanDict


class DescribeSavingsPlansResponse(SdkBaseModel):
    savings_plans: Optional[list[SavingsPlan]] = Field(default=UNSET, alias="savingsPlans")
    """Information about the Savings Plans."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSavingsPlansResponseDict(TypedDict):
    savings_plans: NotRequired[list[SavingsPlanDict]]
    next_token: NotRequired[str]
