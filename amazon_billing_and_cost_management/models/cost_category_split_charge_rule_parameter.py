from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CostCategorySplitChargeRuleParameter(SdkBaseModel):
    type_: Literal["ALLOCATION_PERCENTAGES"] = Field(default="ALLOCATION_PERCENTAGES", alias="Type")
    """The parameter type."""

    values: list[str] = Field(alias="Values")
    """The parameter values."""


class CostCategorySplitChargeRuleParameterDict(TypedDict):
    type_: Literal["ALLOCATION_PERCENTAGES"]
    values: list[str]
