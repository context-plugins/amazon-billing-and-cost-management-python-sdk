from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .procurement_portal import ProcurementPortal, ProcurementPortalDict


class ListProcurementPortalsResponse(SdkBaseModel):
    procurement_portals: list[ProcurementPortal] = Field(alias="ProcurementPortals")
    """The list of procurement portals available for configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next set of results, or null if there are no more results."""


class ListProcurementPortalsResponseDict(TypedDict):
    procurement_portals: list[ProcurementPortalDict]
    next_token: NotRequired[str]
