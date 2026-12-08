from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_put_tax_registration_error import BatchPutTaxRegistrationError, BatchPutTaxRegistrationErrorDict
from .enums.status_variant_olutfc import StatusVariantOlutfcOrStr


class BatchPutTaxRegistrationResponse(SdkBaseModel):
    status: Optional[StatusVariantOlutfcOrStr] = UNSET
    """The status of your TRN stored in the system after processing. Based on the validation occurring on the TRN, the
    status can be Verified, Pending or Rejected."""

    errors: list[BatchPutTaxRegistrationError]
    """List of errors for the accounts the TRN information could not be added or updated to."""


class BatchPutTaxRegistrationResponseDict(TypedDict):
    status: NotRequired[StatusVariantOlutfcOrStr]
    errors: list[BatchPutTaxRegistrationErrorDict]
