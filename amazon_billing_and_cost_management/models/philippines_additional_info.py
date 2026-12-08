from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhilippinesAdditionalInfo(SdkBaseModel):
    is_vat_registered: Optional[bool] = Field(default=UNSET, alias="isVatRegistered")
    """Indicates whether the account is VAT-registered with the Philippines Bureau of Internal Revenue (BIR)."""


class PhilippinesAdditionalInfoDict(TypedDict):
    is_vat_registered: NotRequired[bool]
