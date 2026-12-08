from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_account_enrollment_status import StatusAccountEnrollmentStatusOrStr


class AccountEnrollmentStatus(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID."""

    status: Optional[StatusAccountEnrollmentStatusOrStr] = UNSET
    """The account enrollment status."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="lastUpdatedTimestamp")
    """The time when the account enrollment status was last updated."""

    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    """The time when the account enrollment status was created."""


class AccountEnrollmentStatusDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusAccountEnrollmentStatusOrStr]
    last_updated_timestamp: NotRequired[str]
    created_timestamp: NotRequired[str]
