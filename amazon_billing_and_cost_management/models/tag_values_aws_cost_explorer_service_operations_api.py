from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_absent import MatchOptionAbsentOrStr


class TagValuesAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key for the tag."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The specific value of the tag."""

    match_options: Optional[list[MatchOptionAbsentOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results. MatchOptions is only applicable for actions related to
    cost category. The default values for MatchOptions are EQUALS and CASE_SENSITIVE."""


class TagValuesAwsCostExplorerServiceOperationsApiDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[str]]
    match_options: NotRequired[list[MatchOptionAbsentOrStr]]
