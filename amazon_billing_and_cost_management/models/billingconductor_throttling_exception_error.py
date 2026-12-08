from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingconductorThrottlingExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="RetryAfterSeconds")
    """Number of seconds you can safely retry after the call."""


class BillingconductorThrottlingExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
