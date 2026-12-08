from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .supplemental_tax_registration import SupplementalTaxRegistration, SupplementalTaxRegistrationDict


class ListSupplementalTaxRegistrationsResponse(SdkBaseModel):
    tax_registrations: list[SupplementalTaxRegistration] = Field(alias="taxRegistrations")
    """The list of supplemental tax registrations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListSupplementalTaxRegistrationsResponseDict(TypedDict):
    tax_registrations: list[SupplementalTaxRegistrationDict]
    next_token: NotRequired[str]
