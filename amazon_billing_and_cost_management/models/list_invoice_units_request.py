from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filters import Filters, FiltersDict


class ListInvoiceUnitsRequest(SdkBaseModel):
    filters: Optional[Filters] = Field(default=UNSET, alias="Filters")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used to indicate where the returned list should start from."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of invoice units that can be returned."""

    as_of: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AsOf")
    """The state of an invoice unit at a specified time. You can see legacy invoice units that are currently deleted if
    the AsOf time is set to before it was deleted. If an AsOf is not provided, the default value is the current time."""


class ListInvoiceUnitsRequestDict(TypedDict):
    filters: NotRequired[FiltersDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    as_of: NotRequired[RFC3339DateTime]
