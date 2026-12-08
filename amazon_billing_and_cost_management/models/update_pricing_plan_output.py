from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePricingPlanOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the updated pricing plan."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the pricing plan. The name must be unique to each pricing plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description for the pricing rule."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The pricing rules count that's currently associated with this pricing plan list."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the pricing plan was modified."""


class UpdatePricingPlanOutputDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    size: NotRequired[int]
    last_modified_time: NotRequired[int]
