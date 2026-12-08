from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_absent import MatchOptionAbsentOrStr


class BudgetsCostCategoryValuesAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The unique name of the cost category."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The specific value of the cost category."""

    match_options: Optional[list[MatchOptionAbsentOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results."""


class BudgetsCostCategoryValuesAwsCostExplorerServiceOperationsApiDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[str]]
    match_options: NotRequired[list[MatchOptionAbsentOrStr]]
