from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .free_tier_usage import FreeTierUsage, FreeTierUsageDict


class GetFreeTierUsageResponse(SdkBaseModel):
    free_tier_usages: list[FreeTierUsage] = Field(alias="freeTierUsages")
    """The list of Free Tier usage objects that meet your filter expression."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results to retrieve."""


class GetFreeTierUsageResponseDict(TypedDict):
    free_tier_usages: list[FreeTierUsageDict]
    next_token: NotRequired[str]
