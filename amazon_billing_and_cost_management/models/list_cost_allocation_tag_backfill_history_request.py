from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCostAllocationTagBackfillHistoryRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that are returned for this request."""


class ListCostAllocationTagBackfillHistoryRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
