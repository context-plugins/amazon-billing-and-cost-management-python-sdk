from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePricingPlanRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the pricing plan that you're updating."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the pricing plan. The name must be unique to each pricing plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the pricing plan."""


class UpdatePricingPlanRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
