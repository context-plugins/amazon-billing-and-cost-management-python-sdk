from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BcmPricingCalculatorServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The identifier of the resource that exceeded quota."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that exceeded quota."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The service code that exceeded quota."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The quota code that was exceeded."""


class BcmPricingCalculatorServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
