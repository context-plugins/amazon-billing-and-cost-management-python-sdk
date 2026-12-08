from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_aws_cost_explorer_service_budgets_api import KeyAwsCostExplorerServiceBudgetsApiOrStr
from .enums.match_option import MatchOptionOrStr


class ExpressionDimensionValues(SdkBaseModel):
    key: KeyAwsCostExplorerServiceBudgetsApiOrStr = Field(alias="Key")
    """The name of the dimension that you want to filter on."""

    values: list[str] = Field(alias="Values")
    """The metadata values you can specify to filter upon, so that the results all match at least one of the specified
    values."""

    match_options: Optional[list[MatchOptionOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results. You can specify only one of these values in the
    array."""


class ExpressionDimensionValuesDict(TypedDict):
    key: KeyAwsCostExplorerServiceBudgetsApiOrStr
    values: list[str]
    match_options: NotRequired[list[MatchOptionOrStr]]
