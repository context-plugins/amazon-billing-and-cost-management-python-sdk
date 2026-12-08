from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BcmPricingCalculatorThrottlingExceptionError(SdkBaseModel):
    message: str
    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The service code that exceeded the throttling limit."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The quota code that exceeded the throttling limit."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The service code that exceeded the throttling limit. Retry your request, but if the problem persists, contact
    Amazon Web Services support."""


class BcmPricingCalculatorThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
