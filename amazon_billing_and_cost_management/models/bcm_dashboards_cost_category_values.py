from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option import MatchOptionOrStr


class BcmDashboardsCostCategoryValues(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the cost category to filter on."""

    values: Optional[list[str]] = UNSET
    """The values to match for the specified cost category key."""

    match_options: Optional[list[MatchOptionOrStr]] = Field(default=UNSET, alias="matchOptions")
    """The match options for cost category values, such as EQUALS, CONTAINS, STARTS_WITH, or ENDS_WITH."""


class BcmDashboardsCostCategoryValuesDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[str]]
    match_options: NotRequired[list[MatchOptionOrStr]]
