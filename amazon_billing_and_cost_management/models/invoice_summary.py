from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity import Entity, EntityDict
from .enums.bill_type import BillTypeOrStr
from .enums.einvoice_delivery_status import EinvoiceDeliveryStatusOrStr
from .enums.invoice_frequency import InvoiceFrequencyOrStr
from .enums.invoice_type import InvoiceTypeOrStr
from .enums.receiver_role_invoice_summary import ReceiverRoleInvoiceSummaryOrStr
from .enums.tax_authority_status import TaxAuthorityStatusOrStr
from .invoice_currency_amount import InvoiceCurrencyAmount, InvoiceCurrencyAmountDict
from .invoicing_billing_period import InvoicingBillingPeriod, InvoicingBillingPeriodDict


class InvoiceSummary(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID."""

    invoice_id: Optional[str] = Field(default=UNSET, alias="InvoiceId")
    """The invoice ID."""

    issued_date: Optional[str] = Field(default=UNSET, alias="IssuedDate")
    """The issued date of the invoice."""

    due_date: Optional[str] = Field(default=UNSET, alias="DueDate")
    """The invoice due date."""

    bill_source_accounts: Optional[list[str]] = Field(default=UNSET, alias="BillSourceAccounts")
    """The list of Amazon Web Services account IDs that are the bill source of the invoice. Currently, only a single
    bill source account is returned."""

    bill_source_accounts_total_count: Optional[int] = Field(default=UNSET, alias="BillSourceAccountsTotalCount")
    """The total number of accounts that are the bill source of the invoice."""

    receiver_role: Optional[ReceiverRoleInvoiceSummaryOrStr] = Field(default=UNSET, alias="ReceiverRole")
    """The role of the invoice receiver."""

    entity: Optional[Entity] = Field(default=UNSET, alias="Entity")
    billing_period: Optional[InvoicingBillingPeriod] = Field(default=UNSET, alias="BillingPeriod")
    invoice_frequency: Optional[InvoiceFrequencyOrStr] = Field(default=UNSET, alias="InvoiceFrequency")
    """The frequency of the invoice."""

    bill_type: Optional[BillTypeOrStr] = Field(default=UNSET, alias="BillType")
    """The type of the bill."""

    invoice_type: Optional[InvoiceTypeOrStr] = Field(default=UNSET, alias="InvoiceType")
    """The type of invoice."""

    commercial_invoice_id: Optional[str] = Field(default=UNSET, alias="CommercialInvoiceId")
    """The commercial invoice ID. This is only applicable for tax invoices and identifies the associated commercial
    invoice."""

    original_invoice_id: Optional[str] = Field(default=UNSET, alias="OriginalInvoiceId")
    """The initial or original invoice ID."""

    purchase_order_number: Optional[str] = Field(default=UNSET, alias="PurchaseOrderNumber")
    """The purchase order number associated to the invoice."""

    einvoice_delivery_status: Optional[EinvoiceDeliveryStatusOrStr] = Field(
        default=UNSET, alias="EinvoiceDeliveryStatus"
    )
    """The e-invoice delivery status."""

    tax_authority_status: Optional[TaxAuthorityStatusOrStr] = Field(default=UNSET, alias="TaxAuthorityStatus")
    """The current status of an invoice as reported to the tax authority. This captures scenarios where an invoice may
    be cancelled after issuance."""

    base_currency_amount: Optional[InvoiceCurrencyAmount] = Field(default=UNSET, alias="BaseCurrencyAmount")
    tax_currency_amount: Optional[InvoiceCurrencyAmount] = Field(default=UNSET, alias="TaxCurrencyAmount")
    payment_currency_amount: Optional[InvoiceCurrencyAmount] = Field(default=UNSET, alias="PaymentCurrencyAmount")


class InvoiceSummaryDict(TypedDict):
    account_id: NotRequired[str]
    invoice_id: NotRequired[str]
    issued_date: NotRequired[str]
    due_date: NotRequired[str]
    bill_source_accounts: NotRequired[list[str]]
    bill_source_accounts_total_count: NotRequired[int]
    receiver_role: NotRequired[ReceiverRoleInvoiceSummaryOrStr]
    entity: NotRequired[EntityDict]
    billing_period: NotRequired[InvoicingBillingPeriodDict]
    invoice_frequency: NotRequired[InvoiceFrequencyOrStr]
    bill_type: NotRequired[BillTypeOrStr]
    invoice_type: NotRequired[InvoiceTypeOrStr]
    commercial_invoice_id: NotRequired[str]
    original_invoice_id: NotRequired[str]
    purchase_order_number: NotRequired[str]
    einvoice_delivery_status: NotRequired[EinvoiceDeliveryStatusOrStr]
    tax_authority_status: NotRequired[TaxAuthorityStatusOrStr]
    base_currency_amount: NotRequired[InvoiceCurrencyAmountDict]
    tax_currency_amount: NotRequired[InvoiceCurrencyAmountDict]
    payment_currency_amount: NotRequired[InvoiceCurrencyAmountDict]
