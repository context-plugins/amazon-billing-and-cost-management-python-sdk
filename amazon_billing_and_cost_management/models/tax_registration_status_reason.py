from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaxRegistrationStatusReason(SdkBaseModel):
    code: Optional[str] = UNSET
    """A code that identifies the rejection reason (for example, NIT_MISMATCH or ENCRYPTED_PDF). If the reason isn't
    recognized, the value is OTHER. New codes might be added in the future."""

    message: Optional[str] = UNSET
    """A description of the rejection reason in English."""


class TaxRegistrationStatusReasonDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
