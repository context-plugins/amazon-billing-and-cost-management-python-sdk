from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListBillScenarioCommitmentModificationsRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The unique identifier of the bill scenario to list commitment modifications for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillScenarioCommitmentModificationsRequestDict(TypedDict):
    bill_scenario_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
