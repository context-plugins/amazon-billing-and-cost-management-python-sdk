from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExpressionFilter(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key or attribute to filter on."""

    match_options: Optional[list[str]] = Field(default=UNSET, alias="matchOptions")
    """The match options for the filter (e.g., equals, contains)."""

    values: Optional[list[str]] = UNSET
    """The values to match against."""


class ExpressionFilterDict(TypedDict):
    key: NotRequired[str]
    match_options: NotRequired[list[str]]
    values: NotRequired[list[str]]
