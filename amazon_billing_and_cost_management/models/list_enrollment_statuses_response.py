from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_enrollment_status import AccountEnrollmentStatus, AccountEnrollmentStatusDict


class ListEnrollmentStatusesResponse(SdkBaseModel):
    items: Optional[list[AccountEnrollmentStatus]] = UNSET
    """The enrollment status of a specific account ID, including creation and last updated timestamps."""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """The enrollment status of all member accounts in the organization if the account is the management account or
    delegated administrator."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListEnrollmentStatusesResponseDict(TypedDict):
    items: NotRequired[list[AccountEnrollmentStatusDict]]
    include_member_accounts: NotRequired[bool]
    next_token: NotRequired[str]
