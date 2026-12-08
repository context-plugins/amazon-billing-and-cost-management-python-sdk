from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociatePricingRulesOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the pricing plan that the pricing rules successfully disassociated from."""


class DisassociatePricingRulesOutputDict(TypedDict):
    arn: NotRequired[str]
