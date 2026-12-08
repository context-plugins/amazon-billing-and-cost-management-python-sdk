from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCreditsRequest(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID. Must be a 12-digit numeric string."""

    start_date: str = Field(alias="startDate")
    """The start date for the credit period as Unix epoch seconds. Must be a past date that is not more than one year
    before the current date."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The end date for the credit period as Unix epoch seconds. Must not be a future date and must be on or after
    startDate. Defaults to the current date when omitted."""

    payer_account_flag: Optional[bool] = Field(default=UNSET, alias="payerAccountFlag")
    """When true and the caller is the management account, the response aggregates credits across the entire
    consolidated billing family. When false or omitted, returns only credits for the specified accountId."""


class GetCreditsRequestDict(TypedDict):
    account_id: str
    start_date: str
    end_date: NotRequired[str]
    payer_account_flag: NotRequired[bool]
