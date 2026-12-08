from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_olutfc import StatusVariantOlutfcOrStr


class PutTaxRegistrationResponse(SdkBaseModel):
    status: Optional[StatusVariantOlutfcOrStr] = UNSET
    """The status of your TRN stored in the system after processing. Based on the validation occurring on the TRN, the
    status can be Verified, Pending or Rejected."""


class PutTaxRegistrationResponseDict(TypedDict):
    status: NotRequired[StatusVariantOlutfcOrStr]
