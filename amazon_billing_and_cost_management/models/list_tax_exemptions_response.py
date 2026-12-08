from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_exemption_details import TaxExemptionDetails, TaxExemptionDetailsDict


class ListTaxExemptionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""

    tax_exemption_details_map: Optional[dict[str, TaxExemptionDetails]] = Field(
        default=UNSET, alias="taxExemptionDetailsMap"
    )
    """The tax exemption details map of accountId and tax exemption details."""


class ListTaxExemptionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    tax_exemption_details_map: NotRequired[dict[str, TaxExemptionDetailsDict]]
