from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource."""

    resource_type: str = Field(alias="resourceType")
    """The type of Amazon Web Services resource."""

    service_code: str = Field(alias="serviceCode")
    """The container for the serviceCode."""

    quota_code: str = Field(alias="quotaCode")
    """The container for the quotaCode."""


class BillingServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: str
    quota_code: str
