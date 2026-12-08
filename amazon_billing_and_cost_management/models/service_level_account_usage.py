from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceLevelAccountUsage(SdkBaseModel):
    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The service code for which to return Support-eligible spend data."""

    total_support_eligible_spend: Optional[str] = Field(default=UNSET, alias="totalSupportEligibleSpend")
    """The total support-eligible spend for the service."""


class ServiceLevelAccountUsageDict(TypedDict):
    service_code: NotRequired[str]
    total_support_eligible_spend: NotRequired[str]
