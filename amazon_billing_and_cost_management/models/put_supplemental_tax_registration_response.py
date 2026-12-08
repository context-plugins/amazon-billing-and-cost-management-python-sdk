from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_put_supplemental_tax_registration_response import StatusPutSupplementalTaxRegistrationResponseOrStr


class PutSupplementalTaxRegistrationResponse(SdkBaseModel):
    authority_id: str = Field(alias="authorityId")
    """Unique authority ID for the supplemental TRN information that was stored."""

    status: StatusPutSupplementalTaxRegistrationResponseOrStr
    """The status of the supplemental TRN stored in the system after processing. Based on the validation occurring on
    the TRN, the status can be Verified, Pending, Rejected, or Deleted."""


class PutSupplementalTaxRegistrationResponseDict(TypedDict):
    authority_id: str
    status: StatusPutSupplementalTaxRegistrationResponseOrStr
