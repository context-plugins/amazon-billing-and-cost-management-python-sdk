from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .invoice_unit_rule import InvoiceUnitRule, InvoiceUnitRuleDict


class InvoiceUnit(SdkBaseModel):
    invoice_unit_arn: Optional[str] = Field(default=UNSET, alias="InvoiceUnitArn")
    """ARN to identify an invoice unit. This information can't be modified or deleted."""

    invoice_receiver: Optional[str] = Field(default=UNSET, alias="InvoiceReceiver")
    """The account that receives invoices related to the invoice unit."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A unique name that is distinctive within your Amazon Web Services."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The assigned description for an invoice unit. This information can't be modified or deleted."""

    tax_inheritance_disabled: Optional[bool] = Field(default=UNSET, alias="TaxInheritanceDisabled")
    """Whether the invoice unit based tax inheritance is/ should be enabled or disabled."""

    rule: Optional[InvoiceUnitRule] = Field(default=UNSET, alias="Rule")
    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModified")
    """The last time the invoice unit was updated. This is important to determine the version of invoice unit
    configuration used to create the invoices. Any invoice created after this modified time will use this invoice unit
    configuration."""


class InvoiceUnitDict(TypedDict):
    invoice_unit_arn: NotRequired[str]
    invoice_receiver: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    tax_inheritance_disabled: NotRequired[bool]
    rule: NotRequired[InvoiceUnitRuleDict]
    last_modified: NotRequired[RFC3339DateTime]
