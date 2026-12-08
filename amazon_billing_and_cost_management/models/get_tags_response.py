from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTagsResponse(SdkBaseModel):
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""

    tags: list[str] = Field(alias="Tags")
    """The tags that match your request."""

    return_size: int = Field(alias="ReturnSize")
    """The number of query results that Amazon Web Services returns at a time."""

    total_size: int = Field(alias="TotalSize")
    """The total number of query results."""


class GetTagsResponseDict(TypedDict):
    next_page_token: NotRequired[str]
    tags: list[str]
    return_size: int
    total_size: int
