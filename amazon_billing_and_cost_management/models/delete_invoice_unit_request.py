from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteInvoiceUnitRequest(SdkBaseModel):
    invoice_unit_arn: str = Field(alias="InvoiceUnitArn")
    """The ARN to identify an invoice unit. This information can't be modified or deleted."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class DeleteInvoiceUnitRequestDict(TypedDict):
    invoice_unit_arn: str
    client_token: NotRequired[str]
