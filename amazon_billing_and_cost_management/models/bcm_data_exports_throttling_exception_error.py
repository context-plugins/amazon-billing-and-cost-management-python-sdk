from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BcmDataExportsThrottlingExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    quota_code: Optional[str] = Field(default=UNSET, alias="QuotaCode")
    """The quota code that exceeded the throttling limit."""

    service_code: Optional[str] = Field(default=UNSET, alias="ServiceCode")
    """The service code that exceeded the throttling limit. It will always be
    “AWSBillingAndCostManagementDataExports”."""


class BcmDataExportsThrottlingExceptionErrorDict(TypedDict):
    message: str
    quota_code: NotRequired[str]
    service_code: NotRequired[str]
