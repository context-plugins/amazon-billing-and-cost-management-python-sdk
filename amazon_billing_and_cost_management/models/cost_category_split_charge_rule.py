from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_split_charge_rule_parameter import (
    CostCategorySplitChargeRuleParameter,
    CostCategorySplitChargeRuleParameterDict,
)
from .enums.method import MethodOrStr


class CostCategorySplitChargeRule(SdkBaseModel):
    source: str = Field(alias="Source")
    """The cost category value that you want to split. That value can't be used as a source or a target in other split
    charge rules. To indicate uncategorized costs, you can use an empty string as the source."""

    targets: list[str] = Field(alias="Targets")
    """The cost category values that you want to split costs across. These values can't be used as a source in other
    split charge rules."""

    method: MethodOrStr = Field(alias="Method")
    """The method that's used to define how to split your source costs across your targets. Proportional - Allocates
    charges across your targets based on the proportional weighted cost of each target. Fixed - Allocates charges across
    your targets based on your defined allocation percentage. >Even - Allocates costs evenly across all targets."""

    parameters: Optional[list[CostCategorySplitChargeRuleParameter]] = Field(default=UNSET, alias="Parameters")
    """The parameters for a split charge method. This is only required for the FIXED method."""


class CostCategorySplitChargeRuleDict(TypedDict):
    source: str
    targets: list[str]
    method: MethodOrStr
    parameters: NotRequired[list[CostCategorySplitChargeRuleParameterDict]]
