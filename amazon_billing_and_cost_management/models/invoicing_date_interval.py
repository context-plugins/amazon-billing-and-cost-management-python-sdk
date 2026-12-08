from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingDateInterval(SdkBaseModel):
    start_date: str = Field(alias="StartDate")
    """The beginning of the time period that you want invoice-related documents for. The start date is inclusive. For
    example, if start is 2019-01-01, AWS retrieves invoices starting at 2019-01-01 up to the end date."""

    end_date: str = Field(alias="EndDate")
    """The end of the time period that you want invoice-related documents for. The end date is exclusive. For example,
    if end is 2019-01-10, Amazon Web Services retrieves invoice-related documents from the start date up to, but not
    including, 2018-01-10."""


class InvoicingDateIntervalDict(TypedDict):
    start_date: str
    end_date: str
