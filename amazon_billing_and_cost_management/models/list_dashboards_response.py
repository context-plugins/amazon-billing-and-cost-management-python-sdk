from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dashboard_reference import DashboardReference, DashboardReferenceDict


class ListDashboardsResponse(SdkBaseModel):
    dashboards: list[DashboardReference]
    """An array of dashboard references, containing basic information about each dashboard."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to retrieve the next page of results. Not returned if there are no more results to retrieve."""


class ListDashboardsResponseDict(TypedDict):
    dashboards: list[DashboardReferenceDict]
    next_token: NotRequired[str]
