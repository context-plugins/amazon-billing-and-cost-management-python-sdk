from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_exemption_details import TaxExemptionDetails, TaxExemptionDetailsDict


class BatchGetTaxExemptionsResponse(SdkBaseModel):
    tax_exemption_details_map: Optional[dict[str, TaxExemptionDetails]] = Field(
        default=UNSET, alias="taxExemptionDetailsMap"
    )
    """The tax exemption details map of accountId and tax exemption details."""

    failed_accounts: Optional[list[str]] = Field(default=UNSET, alias="failedAccounts")
    """The list of accounts that failed to get tax exemptions."""


class BatchGetTaxExemptionsResponseDict(TypedDict):
    tax_exemption_details_map: NotRequired[dict[str, TaxExemptionDetailsDict]]
    failed_accounts: NotRequired[list[str]]
