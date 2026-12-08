from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_processing_status import CostCategoryProcessingStatus, CostCategoryProcessingStatusDict
from .cost_category_rule import CostCategoryRule, CostCategoryRuleDict
from .cost_category_split_charge_rule import CostCategorySplitChargeRule, CostCategorySplitChargeRuleDict


class CostCategory(SdkBaseModel):
    cost_category_arn: str = Field(alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    effective_start: str = Field(alias="EffectiveStart")
    """The effective start date of your cost category."""

    effective_end: Optional[str] = Field(default=UNSET, alias="EffectiveEnd")
    """The effective end date of your cost category."""

    name: str = Field(alias="Name")
    rule_version: Literal["CostCategoryExpression.v1"] = Field(default="CostCategoryExpression.v1", alias="RuleVersion")
    rules: list[CostCategoryRule] = Field(alias="Rules")
    """The rules are processed in order. If there are multiple rules that match the line item, then the first rule to
    match is used to determine that cost category value."""

    split_charge_rules: Optional[list[CostCategorySplitChargeRule]] = Field(default=UNSET, alias="SplitChargeRules")
    """The split charge rules that are used to allocate your charges between your cost category values."""

    processing_status: Optional[list[CostCategoryProcessingStatus]] = Field(default=UNSET, alias="ProcessingStatus")
    """The list of processing statuses for Cost Management products for a specific cost category."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")


class CostCategoryDict(TypedDict):
    cost_category_arn: str
    effective_start: str
    effective_end: NotRequired[str]
    name: str
    rule_version: Literal["CostCategoryExpression.v1"]
    rules: list[CostCategoryRuleDict]
    split_charge_rules: NotRequired[list[CostCategorySplitChargeRuleDict]]
    processing_status: NotRequired[list[CostCategoryProcessingStatusDict]]
    default_value: NotRequired[str]
