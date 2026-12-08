from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authority import Authority, AuthorityDict
from .enums.status_tax_exemption import StatusTaxExemptionOrStr
from .tax_exemption_type import TaxExemptionType, TaxExemptionTypeDict


class TaxExemption(SdkBaseModel):
    authority: Authority
    tax_exemption_type: TaxExemptionType = Field(alias="taxExemptionType")
    effective_date: Optional[str] = Field(default=UNSET, alias="effectiveDate")
    """The tax exemption effective date."""

    expiration_date: Optional[str] = Field(default=UNSET, alias="expirationDate")
    """The tax exemption expiration date."""

    system_effective_date: Optional[str] = Field(default=UNSET, alias="systemEffectiveDate")
    """The tax exemption recording time in the TaxSettings system."""

    status: Optional[StatusTaxExemptionOrStr] = UNSET
    """The tax exemption status."""


class TaxExemptionDict(TypedDict):
    authority: AuthorityDict
    tax_exemption_type: TaxExemptionTypeDict
    effective_date: NotRequired[str]
    expiration_date: NotRequired[str]
    system_effective_date: NotRequired[str]
    status: NotRequired[StatusTaxExemptionOrStr]
