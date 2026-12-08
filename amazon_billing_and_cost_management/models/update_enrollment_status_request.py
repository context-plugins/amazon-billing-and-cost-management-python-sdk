from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_enrollment_status_request import StatusUpdateEnrollmentStatusRequestOrStr


class UpdateEnrollmentStatusRequest(SdkBaseModel):
    status: StatusUpdateEnrollmentStatusRequestOrStr
    """Sets the account status."""

    include_member_accounts: Optional[bool] = Field(default=UNSET, alias="includeMemberAccounts")
    """Indicates whether to enroll member accounts of the organization if the account is the management account or
    delegated administrator."""


class UpdateEnrollmentStatusRequestDict(TypedDict):
    status: StatusUpdateEnrollmentStatusRequestOrStr
    include_member_accounts: NotRequired[bool]
