from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSupplementalTaxRegistrationRequest(SdkBaseModel):
    authority_id: str = Field(alias="authorityId")
    """The unique authority Id for the supplemental TRN information that needs to be deleted."""


class DeleteSupplementalTaxRegistrationRequestDict(TypedDict):
    authority_id: str
