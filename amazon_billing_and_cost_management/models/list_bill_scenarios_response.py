from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_summary import BillScenarioSummary, BillScenarioSummaryDict


class ListBillScenariosResponse(SdkBaseModel):
    items: Optional[list[BillScenarioSummary]] = UNSET
    """The list of bill scenarios for the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillScenariosResponseDict(TypedDict):
    items: NotRequired[list[BillScenarioSummaryDict]]
    next_token: NotRequired[str]
