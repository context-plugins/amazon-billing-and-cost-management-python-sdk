from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .procurement_portal_preference_summary import (
    ProcurementPortalPreferenceSummary,
    ProcurementPortalPreferenceSummaryDict,
)


class ListProcurementPortalPreferencesResponse(SdkBaseModel):
    procurement_portal_preferences: Optional[list[ProcurementPortalPreferenceSummary]] = Field(
        default=UNSET, alias="ProcurementPortalPreferences"
    )
    """The list of procurement portal preferences associated with the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next set of results, or null if there are no more results."""


class ListProcurementPortalPreferencesResponseDict(TypedDict):
    procurement_portal_preferences: NotRequired[list[ProcurementPortalPreferenceSummaryDict]]
    next_token: NotRequired[str]
