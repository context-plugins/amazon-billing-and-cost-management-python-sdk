from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingconductorInternalServerExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="RetryAfterSeconds")
    """Number of seconds you can retry after the call."""


class BillingconductorInternalServerExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
