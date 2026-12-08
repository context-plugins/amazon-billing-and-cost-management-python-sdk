from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePricingRuleOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the created pricing rule."""


class CreatePricingRuleOutputDict(TypedDict):
    arn: NotRequired[str]
