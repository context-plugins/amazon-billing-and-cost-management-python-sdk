from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .freetier_expression import FreetierExpression, FreetierExpressionDict


class GetFreeTierUsageRequest(SdkBaseModel):
    filter: Optional[FreetierExpression] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response. MaxResults means that there can be up to the specified
    number of values, but there might be fewer results based on your filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results to retrieve."""


class GetFreeTierUsageRequestDict(TypedDict):
    filter: NotRequired[FreetierExpressionDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
