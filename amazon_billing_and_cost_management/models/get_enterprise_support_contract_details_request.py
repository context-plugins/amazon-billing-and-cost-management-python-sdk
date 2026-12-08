from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEnterpriseSupportContractDetailsRequest(SdkBaseModel):
    billing_month: str = Field(alias="billingMonth")
    """The billing month in YYYY-MM format. This must be a month in the past."""


class GetEnterpriseSupportContractDetailsRequestDict(TypedDict):
    billing_month: str
