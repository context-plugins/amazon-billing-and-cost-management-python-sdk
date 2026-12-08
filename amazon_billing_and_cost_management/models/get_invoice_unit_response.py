from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .invoice_unit_rule import InvoiceUnitRule, InvoiceUnitRuleDict


class GetInvoiceUnitResponse(SdkBaseModel):
    invoice_unit_arn: Optional[str] = Field(default=UNSET, alias="InvoiceUnitArn")
    """The ARN to identify an invoice unit. This information can't be modified or deleted."""

    invoice_receiver: Optional[str] = Field(default=UNSET, alias="InvoiceReceiver")
    """The Amazon Web Services account ID chosen to be the receiver of an invoice unit. All invoices generated for that
    invoice unit will be sent to this account ID."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The unique name of the invoice unit that is shown on the generated invoice."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The assigned description for an invoice unit."""

    tax_inheritance_disabled: Optional[bool] = Field(default=UNSET, alias="TaxInheritanceDisabled")
    """Whether the invoice unit based tax inheritance is/ should be enabled or disabled."""

    rule: Optional[InvoiceUnitRule] = Field(default=UNSET, alias="Rule")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The most recent date the invoice unit response was updated."""


class GetInvoiceUnitResponseDict(TypedDict):
    invoice_unit_arn: NotRequired[str]
    invoice_receiver: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tax_inheritance_disabled: NotRequired[bool]
    rule: NotRequired[InvoiceUnitRuleDict]
    last_modified: NotRequired[RFC3339DateTime]
