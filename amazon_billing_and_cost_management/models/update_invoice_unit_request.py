from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_unit_rule import InvoiceUnitRule, InvoiceUnitRuleDict


class UpdateInvoiceUnitRequest(SdkBaseModel):
    invoice_unit_arn: str = Field(alias="InvoiceUnitArn")
    """The ARN to identify an invoice unit. This information can't be modified or deleted."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The assigned description for an invoice unit. This information can't be modified or deleted."""

    tax_inheritance_disabled: Optional[bool] = Field(default=UNSET, alias="TaxInheritanceDisabled")
    """Whether the invoice unit based tax inheritance is/ should be enabled or disabled."""

    rule: Optional[InvoiceUnitRule] = Field(default=UNSET, alias="Rule")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class UpdateInvoiceUnitRequestDict(TypedDict):
    invoice_unit_arn: str
    description: NotRequired[str]
    tax_inheritance_disabled: NotRequired[bool]
    rule: NotRequired[InvoiceUnitRuleDict]
    client_token: NotRequired[str]
