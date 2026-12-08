from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_exemption_type import TaxExemptionType, TaxExemptionTypeDict


class GetTaxExemptionTypesResponse(SdkBaseModel):
    tax_exemption_types: Optional[list[TaxExemptionType]] = Field(default=UNSET, alias="taxExemptionTypes")
    """The supported types of tax exemptions."""


class GetTaxExemptionTypesResponseDict(TypedDict):
    tax_exemption_types: NotRequired[list[TaxExemptionTypeDict]]
