from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_profile import InvoiceProfile, InvoiceProfileDict


class BatchGetInvoiceProfileResponse(SdkBaseModel):
    profiles: Optional[list[InvoiceProfile]] = Field(default=UNSET, alias="Profiles")
    """A list of invoice profiles corresponding to the requested accounts."""


class BatchGetInvoiceProfileResponseDict(TypedDict):
    profiles: NotRequired[list[InvoiceProfileDict]]
