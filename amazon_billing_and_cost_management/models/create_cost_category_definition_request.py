from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_rule import CostCategoryRule, CostCategoryRuleDict
from .cost_category_split_charge_rule import CostCategorySplitChargeRule, CostCategorySplitChargeRuleDict
from .resource_tag import ResourceTag, ResourceTagDict


class CreateCostCategoryDefinitionRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    effective_start: Optional[str] = Field(default=UNSET, alias="EffectiveStart")
    """The cost category's effective start date. It can only be a billing start date (first day of the month). If the
    date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or
    in the future."""

    rule_version: Literal["CostCategoryExpression.v1"] = Field(default="CostCategoryExpression.v1", alias="RuleVersion")
    rules: list[CostCategoryRule] = Field(alias="Rules")
    """The cost category rules used to categorize costs. For more information, see CostCategoryRule."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    split_charge_rules: Optional[list[CostCategorySplitChargeRule]] = Field(default=UNSET, alias="SplitChargeRules")
    """The split charge rules used to allocate your charges between your cost category values."""

    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An optional list of tags to associate with the specified CostCategory . You can use resource tags to control
    access to your cost category using IAM policies. Each tag consists of a key and a value, and each key must be unique
    for the resource. The following restrictions apply to resource tags: Although the maximum number of array members is
    200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services
    use The maximum length of a key is 128 characters The maximum length of a value is 256 characters Keys and values
    can only contain alphanumeric"""


class CreateCostCategoryDefinitionRequestDict(TypedDict):
    name: str
    effective_start: NotRequired[str]
    rule_version: Literal["CostCategoryExpression.v1"]
    rules: list[CostCategoryRuleDict]
    default_value: NotRequired[str]
    split_charge_rules: NotRequired[list[CostCategorySplitChargeRuleDict]]
    resource_tags: NotRequired[list[ResourceTagDict]]
