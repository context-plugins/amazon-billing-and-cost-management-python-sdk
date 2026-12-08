from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoicingInternalServerExceptionError(SdkBaseModel):
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The processing request failed because of an unknown error, exception, or failure."""

    message: Optional[str] = UNSET


class InvoicingInternalServerExceptionErrorDict(TypedDict):
    retry_after_seconds: NotRequired[int]
    message: NotRequired[str]
