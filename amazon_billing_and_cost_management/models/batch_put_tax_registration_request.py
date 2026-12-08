from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tax_registration_entry import TaxRegistrationEntry, TaxRegistrationEntryDict


class BatchPutTaxRegistrationRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """List of unique account identifiers."""

    tax_registration_entry: TaxRegistrationEntry = Field(alias="taxRegistrationEntry")


class BatchPutTaxRegistrationRequestDict(TypedDict):
    account_ids: list[str]
    tax_registration_entry: TaxRegistrationEntryDict
