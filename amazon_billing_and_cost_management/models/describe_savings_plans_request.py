from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_describe_savings_plans_request import StateDescribeSavingsPlansRequestOrStr
from .savings_plan_filter import SavingsPlanFilter, SavingsPlanFilterDict


class DescribeSavingsPlansRequest(SdkBaseModel):
    savings_plan_arns: Optional[list[str]] = Field(default=UNSET, alias="savingsPlanArns")
    """The Amazon Resource Names (ARN) of the Savings Plans."""

    savings_plan_ids: Optional[list[str]] = Field(default=UNSET, alias="savingsPlanIds")
    """The IDs of the Savings Plans."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return with a single call. To retrieve additional results, make another call
    with the returned token value."""

    states: Optional[list[StateDescribeSavingsPlansRequestOrStr]] = UNSET
    """The current states of the Savings Plans."""

    filters: Optional[list[SavingsPlanFilter]] = UNSET
    """The filters."""


class DescribeSavingsPlansRequestDict(TypedDict):
    savings_plan_arns: NotRequired[list[str]]
    savings_plan_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    states: NotRequired[list[StateDescribeSavingsPlansRequestOrStr]]
    filters: NotRequired[list[SavingsPlanFilterDict]]
