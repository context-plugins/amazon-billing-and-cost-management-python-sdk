from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingconductorInternalServerException(SdkBaseModel):
    message: str = Field(alias="Message")
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="RetryAfterSeconds")
    """Number of seconds you can retry after the call."""


class BillingconductorInternalServerExceptionDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
