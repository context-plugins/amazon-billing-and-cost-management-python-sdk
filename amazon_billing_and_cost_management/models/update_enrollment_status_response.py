from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateEnrollmentStatusResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    """The enrollment status of the account."""


class UpdateEnrollmentStatusResponseDict(TypedDict):
    status: NotRequired[str]
