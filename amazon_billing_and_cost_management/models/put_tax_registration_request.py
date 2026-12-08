from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_registration_entry import TaxRegistrationEntry, TaxRegistrationEntryDict


class PutTaxRegistrationRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Your unique account identifier."""

    tax_registration_entry: TaxRegistrationEntry = Field(alias="taxRegistrationEntry")


class PutTaxRegistrationRequestDict(TypedDict):
    account_id: NotRequired[str]
    tax_registration_entry: TaxRegistrationEntryDict
