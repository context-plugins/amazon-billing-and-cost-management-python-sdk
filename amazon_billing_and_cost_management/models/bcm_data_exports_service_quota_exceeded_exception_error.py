from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BcmDataExportsServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier of the resource that exceeded quota."""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of the resource that exceeded quota."""

    quota_code: str = Field(alias="QuotaCode")
    """The quota code that was exceeded."""

    service_code: str = Field(alias="ServiceCode")
    """The service code that exceeded quota. It will always be “AWSBillingAndCostManagementDataExports”."""


class BcmDataExportsServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    quota_code: str
    service_code: str
