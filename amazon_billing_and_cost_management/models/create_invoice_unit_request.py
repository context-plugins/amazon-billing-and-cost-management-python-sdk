from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_unit_rule import InvoiceUnitRule, InvoiceUnitRuleDict
from .invoicing_resource_tag import InvoicingResourceTag, InvoicingResourceTagDict


class CreateInvoiceUnitRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique name of the invoice unit that is shown on the generated invoice. This can't be changed once it is set.
    To change this name, you must delete the invoice unit recreate."""

    invoice_receiver: str = Field(alias="InvoiceReceiver")
    """The Amazon Web Services account ID chosen to be the receiver of an invoice unit. All invoices generated for that
    invoice unit will be sent to this account ID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The invoice unit's description. This can be changed at a later time."""

    tax_inheritance_disabled: Optional[bool] = Field(default=UNSET, alias="TaxInheritanceDisabled")
    """Whether the invoice unit based tax inheritance is/ should be enabled or disabled."""

    rule: InvoiceUnitRule = Field(alias="Rule")
    resource_tags: Optional[list[InvoicingResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """The tag structure that contains a tag key and value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class CreateInvoiceUnitRequestDict(TypedDict):
    name: str
    invoice_receiver: str
    description: NotRequired[str]
    tax_inheritance_disabled: NotRequired[bool]
    rule: InvoiceUnitRuleDict
    resource_tags: NotRequired[list[InvoicingResourceTagDict]]
    client_token: NotRequired[str]
