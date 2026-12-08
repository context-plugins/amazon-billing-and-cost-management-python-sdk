from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filters(SdkBaseModel):
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """An optional input to the list API. You can specify a list of invoice unit names inside filters to return invoice
    units that match only the specified invoice unit names. If multiple names are provided, the result is an OR
    condition (match any) of the specified invoice unit names."""

    invoice_receivers: Optional[list[str]] = Field(default=UNSET, alias="InvoiceReceivers")
    """You can specify a list of Amazon Web Services account IDs inside filters to return invoice units that match only
    the specified accounts. If multiple accounts are provided, the result is an OR condition (match any) of the
    specified accounts. This filter only matches the specified accounts on the invoice receivers of the invoice
    units."""

    accounts: Optional[list[str]] = Field(default=UNSET, alias="Accounts")
    """You can specify a list of Amazon Web Services account IDs inside filters to return invoice units that match only
    the specified accounts. If multiple accounts are provided, the result is an OR condition (match any) of the
    specified accounts. The specified account IDs are matched with either the receiver or the linked accounts in the
    rules."""

    bill_source_accounts: Optional[list[str]] = Field(default=UNSET, alias="BillSourceAccounts")
    """A list of Amazon Web Services account IDs used to filter invoice units. These are payer accounts from other
    Organizations that have delegated their billing responsibility to the receiver account through the billing transfer
    feature."""


class FiltersDict(TypedDict):
    names: NotRequired[list[str]]
    invoice_receivers: NotRequired[list[str]]
    accounts: NotRequired[list[str]]
    bill_source_accounts: NotRequired[list[str]]
