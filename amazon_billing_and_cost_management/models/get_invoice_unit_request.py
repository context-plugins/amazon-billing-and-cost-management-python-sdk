from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetInvoiceUnitRequest(SdkBaseModel):
    invoice_unit_arn: str = Field(alias="InvoiceUnitArn")
    """The ARN to identify an invoice unit. This information can't be modified or deleted."""

    as_of: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AsOf")
    """The state of an invoice unit at a specified time. You can see legacy invoice units that are currently deleted if
    the AsOf time is set to before it was deleted. If an AsOf is not provided, the default value is the current time."""


class GetInvoiceUnitRequestDict(TypedDict):
    invoice_unit_arn: str
    as_of: NotRequired[RFC3339DateTime]
