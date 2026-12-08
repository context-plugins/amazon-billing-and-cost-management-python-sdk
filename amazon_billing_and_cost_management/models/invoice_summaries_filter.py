from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.receiver_role import ReceiverRoleOrStr
from .invoicing_billing_period import InvoicingBillingPeriod, InvoicingBillingPeriodDict
from .invoicing_date_interval import InvoicingDateInterval, InvoicingDateIntervalDict


class InvoiceSummariesFilter(SdkBaseModel):
    time_interval: Optional[InvoicingDateInterval] = Field(default=UNSET, alias="TimeInterval")
    billing_period: Optional[InvoicingBillingPeriod] = Field(default=UNSET, alias="BillingPeriod")
    invoicing_entity: Optional[str] = Field(default=UNSET, alias="InvoicingEntity")
    """The name of the entity that issues the Amazon Web Services invoice."""

    receiver_role: Optional[ReceiverRoleOrStr] = Field(default=UNSET, alias="ReceiverRole")
    """The role of the invoice receiver to filter by. When ReceiverRole is specified: Data is available starting
    2025-06-01. Queries for periods before 2025-06-01 return a validation error. TimeInterval supports a time interval
    of up to 5 years. Without ReceiverRole, TimeInterval is limited to one month."""


class InvoiceSummariesFilterDict(TypedDict):
    time_interval: NotRequired[InvoicingDateIntervalDict]
    billing_period: NotRequired[InvoicingBillingPeriodDict]
    invoicing_entity: NotRequired[str]
    receiver_role: NotRequired[ReceiverRoleOrStr]
