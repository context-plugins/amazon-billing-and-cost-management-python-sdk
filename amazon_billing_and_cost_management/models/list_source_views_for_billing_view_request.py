from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSourceViewsForBillingViewRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The number of entries a paginated response contains."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that is used on subsequent calls to list billing views."""


class ListSourceViewsForBillingViewRequestDict(TypedDict):
    arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
