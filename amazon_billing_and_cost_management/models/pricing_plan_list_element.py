from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PricingPlanListElement(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a pricing plan."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The pricing plan Amazon Resource Names (ARN). This can be used to uniquely identify a pricing plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The pricing plan description."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The pricing rules count that's currently associated with this pricing plan list element."""

    creation_time: Optional[int] = Field(default=UNSET, alias="CreationTime")
    """The time when the pricing plan was created."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the pricing plan was modified."""


class PricingPlanListElementDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    size: NotRequired[int]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
