from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoiceUnitRule(SdkBaseModel):
    linked_accounts: Optional[list[str]] = Field(default=UNSET, alias="LinkedAccounts")
    """The list of LINKED_ACCOUNT IDs where charges are included within the invoice unit."""

    bill_source_accounts: Optional[list[str]] = Field(default=UNSET, alias="BillSourceAccounts")
    """A list of Amazon Web Services account IDs that have delegated their billing responsibility to the receiver
    account through transfer billing. Unlike linked accounts, these bill source accounts can be payer accounts from
    other organizations that have authorized billing transfer to this account."""


class InvoiceUnitRuleDict(TypedDict):
    linked_accounts: NotRequired[list[str]]
    bill_source_accounts: NotRequired[list[str]]
