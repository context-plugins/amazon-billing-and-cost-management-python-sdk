from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateBillingViewResponse(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The time when the billing view was created."""


class CreateBillingViewResponseDict(TypedDict):
    arn: str
    created_at: NotRequired[str]
