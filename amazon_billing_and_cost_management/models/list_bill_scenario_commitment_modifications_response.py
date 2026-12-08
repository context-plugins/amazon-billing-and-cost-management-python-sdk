from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_commitment_modification_item import (
    BillScenarioCommitmentModificationItem,
    BillScenarioCommitmentModificationItemDict,
)


class ListBillScenarioCommitmentModificationsResponse(SdkBaseModel):
    items: Optional[list[BillScenarioCommitmentModificationItem]] = UNSET
    """The list of commitment modifications associated with the bill scenario."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results, if any."""


class ListBillScenarioCommitmentModificationsResponseDict(TypedDict):
    items: NotRequired[list[BillScenarioCommitmentModificationItemDict]]
    next_token: NotRequired[str]
