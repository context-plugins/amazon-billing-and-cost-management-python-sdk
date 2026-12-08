from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociatePricingRulesOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The PricingPlanArn that the PricingRuleArns are associated with."""


class AssociatePricingRulesOutputDict(TypedDict):
    arn: NotRequired[str]
