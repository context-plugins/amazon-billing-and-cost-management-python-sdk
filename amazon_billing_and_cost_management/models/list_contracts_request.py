from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContractsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of contracts to return in a single call. Minimum value of 1, maximum value of 100."""


class ListContractsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
