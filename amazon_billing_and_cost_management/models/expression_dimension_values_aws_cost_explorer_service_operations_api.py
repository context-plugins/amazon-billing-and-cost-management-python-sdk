from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_expression_dimension_values import KeyExpressionDimensionValuesOrStr
from .enums.match_option_absent import MatchOptionAbsentOrStr


class ExpressionDimensionValuesAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    key: KeyExpressionDimensionValuesOrStr = Field(alias="Key")
    """The name of the dimension that you want to filter on."""

    values: list[str] = Field(alias="Values")
    """The metadata values you can specify to filter upon, so that the results all match at least one of the specified
    values."""

    match_options: Optional[list[MatchOptionAbsentOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results. You can specify only one of these values in the
    array."""


class ExpressionDimensionValuesAwsCostExplorerServiceOperationsApiDict(TypedDict):
    key: KeyExpressionDimensionValuesOrStr
    values: list[str]
    match_options: NotRequired[list[MatchOptionAbsentOrStr]]
