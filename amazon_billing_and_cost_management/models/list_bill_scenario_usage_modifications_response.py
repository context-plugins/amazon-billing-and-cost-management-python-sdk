from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_usage_modification_item import (
    BillScenarioUsageModificationItem,
    BillScenarioUsageModificationItemDict,
)


class ListBillScenarioUsageModificationsResponse(SdkBaseModel):
    items: Optional[list[BillScenarioUsageModificationItem]] = UNSET
    """The list of usage modifications associated with the bill scenario."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillScenarioUsageModificationsResponseDict(TypedDict):
    items: NotRequired[list[BillScenarioUsageModificationItemDict]]
    next_token: NotRequired[str]
