from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .supplemental_tax_registration_entry import SupplementalTaxRegistrationEntry, SupplementalTaxRegistrationEntryDict


class PutSupplementalTaxRegistrationRequest(SdkBaseModel):
    tax_registration_entry: SupplementalTaxRegistrationEntry = Field(alias="taxRegistrationEntry")


class PutSupplementalTaxRegistrationRequestDict(TypedDict):
    tax_registration_entry: SupplementalTaxRegistrationEntryDict
