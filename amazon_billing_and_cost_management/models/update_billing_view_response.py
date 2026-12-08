from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBillingViewResponse(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The time when the billing view was last updated."""


class UpdateBillingViewResponseDict(TypedDict):
    arn: str
    updated_at: NotRequired[str]
