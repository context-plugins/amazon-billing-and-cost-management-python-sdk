from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePricingPlanRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the pricing plan that you're deleting."""


class DeletePricingPlanRequestDict(TypedDict):
    arn: str
