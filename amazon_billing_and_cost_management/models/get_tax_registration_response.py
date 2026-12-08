from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_registration import TaxRegistration, TaxRegistrationDict


class GetTaxRegistrationResponse(SdkBaseModel):
    tax_registration: Optional[TaxRegistration] = Field(default=UNSET, alias="taxRegistration")


class GetTaxRegistrationResponseDict(TypedDict):
    tax_registration: NotRequired[TaxRegistrationDict]
