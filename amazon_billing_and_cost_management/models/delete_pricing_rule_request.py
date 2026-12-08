from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePricingRuleRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the pricing rule that you are deleting."""


class DeletePricingRuleRequestDict(TypedDict):
    arn: str
