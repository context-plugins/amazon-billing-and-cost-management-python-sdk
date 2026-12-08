from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_preference_summary import BillingPreferenceSummary, BillingPreferenceSummaryDict


class GetBillingPreferencesResponse(SdkBaseModel):
    billing_preferences: list[BillingPreferenceSummary] = Field(alias="billingPreferences")
    """The list of preference entries matching the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token. Present when more pages are available; null when there are no more results."""


class GetBillingPreferencesResponseDict(TypedDict):
    billing_preferences: list[BillingPreferenceSummaryDict]
    next_token: NotRequired[str]
