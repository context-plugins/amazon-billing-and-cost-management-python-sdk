from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_rule import CostCategoryRule, CostCategoryRuleDict
from .cost_category_split_charge_rule import CostCategorySplitChargeRule, CostCategorySplitChargeRuleDict


class UpdateCostCategoryDefinitionRequest(SdkBaseModel):
    cost_category_arn: str = Field(alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    effective_start: Optional[str] = Field(default=UNSET, alias="EffectiveStart")
    """The cost category's effective start date. It can only be a billing start date (first day of the month). If the
    date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or
    in the future."""

    rule_version: Literal["CostCategoryExpression.v1"] = Field(default="CostCategoryExpression.v1", alias="RuleVersion")
    rules: list[CostCategoryRule] = Field(alias="Rules")
    """The Expression object used to categorize costs. For more information, see CostCategoryRule ."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    split_charge_rules: Optional[list[CostCategorySplitChargeRule]] = Field(default=UNSET, alias="SplitChargeRules")
    """The split charge rules used to allocate your charges between your cost category values."""


class UpdateCostCategoryDefinitionRequestDict(TypedDict):
    cost_category_arn: str
    effective_start: NotRequired[str]
    rule_version: Literal["CostCategoryExpression.v1"]
    rules: list[CostCategoryRuleDict]
    default_value: NotRequired[str]
    split_charge_rules: NotRequired[list[CostCategorySplitChargeRuleDict]]
