from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSourceViewsForBillingViewResponse(SdkBaseModel):
    source_views: list[str] = Field(alias="sourceViews")
    """A list of billing views used as the data source for the custom billing view."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that is used on subsequent calls to list billing views."""


class ListSourceViewsForBillingViewResponseDict(TypedDict):
    source_views: list[str]
    next_token: NotRequired[str]
