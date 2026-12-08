from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateInvoiceUnitResponse(SdkBaseModel):
    invoice_unit_arn: Optional[str] = Field(default=UNSET, alias="InvoiceUnitArn")
    """The ARN to identify an invoice unit. This information can't be modified or deleted."""


class CreateInvoiceUnitResponseDict(TypedDict):
    invoice_unit_arn: NotRequired[str]
