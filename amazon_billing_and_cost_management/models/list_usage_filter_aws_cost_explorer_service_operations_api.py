from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_startswith import MatchOptionStartswithOrStr
from .enums.name_list_usage_filter import NameListUsageFilterOrStr


class ListUsageFilterAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    name: NameListUsageFilterOrStr
    """The name of the filter attribute."""

    values: list[str]
    """The values to filter by."""

    match_option: Optional[MatchOptionStartswithOrStr] = Field(default=UNSET, alias="matchOption")
    """The match option for the filter (e.g., equals, contains)."""


class ListUsageFilterAwsCostExplorerServiceOperationsApiDict(TypedDict):
    name: NameListUsageFilterOrStr
    values: list[str]
    match_option: NotRequired[MatchOptionStartswithOrStr]
