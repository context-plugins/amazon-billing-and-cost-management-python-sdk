from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBillEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill estimate to update."""

    name: Optional[str] = UNSET
    """The new name for the bill estimate."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The new expiration date for the bill estimate."""


class UpdateBillEstimateRequestDict(TypedDict):
    identifier: str
    name: NotRequired[str]
    expires_at: NotRequired[str]
