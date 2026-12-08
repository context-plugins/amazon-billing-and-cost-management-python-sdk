from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BcmPricingCalculatorInternalServerExceptionError(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """An internal error has occurred. Retry your request, but if the problem persists, contact Amazon Web Services
    support."""


class BcmPricingCalculatorInternalServerExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]
