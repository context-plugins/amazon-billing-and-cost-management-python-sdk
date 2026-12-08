from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_view_segments_list_element import BillingViewSegmentsListElement, BillingViewSegmentsListElementDict


class ListBillingViewSegmentsResponse(SdkBaseModel):
    items: list[BillingViewSegmentsListElement]
    """A list of billing view segments. Each segment covers a portion of the requested time period. The response omits
    hidden segments, so the segments it returns might not cover the entire requested time period."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that is used on subsequent calls to list billing view segments."""


class ListBillingViewSegmentsResponseDict(TypedDict):
    items: list[BillingViewSegmentsListElementDict]
    next_token: NotRequired[str]
