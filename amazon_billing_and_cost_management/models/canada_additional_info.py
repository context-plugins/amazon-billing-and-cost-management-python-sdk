from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CanadaAdditionalInfo(SdkBaseModel):
    provincial_sales_tax_id: Optional[str] = Field(default=UNSET, alias="provincialSalesTaxId")
    """The provincial sales tax ID for your TRN in Canada. This parameter can represent the following: Provincial sales
    tax ID number for British Columbia and Saskatchewan provinces Manitoba retail sales tax ID number for Manitoba
    province Quebec sales tax ID number for Quebec province The Tax Setting API only accepts this parameter if the TRN
    is specified for the previous provinces. For other provinces, the Tax Settings API doesn't accept this parameter."""

    canada_quebec_sales_tax_number: Optional[str] = Field(default=UNSET, alias="canadaQuebecSalesTaxNumber")
    """The Quebec Sales Tax ID number. Leave blank if you do not have a Quebec Sales Tax ID number."""

    canada_retail_sales_tax_number: Optional[str] = Field(default=UNSET, alias="canadaRetailSalesTaxNumber")
    """Manitoba Retail Sales Tax ID number. Customers purchasing Amazon Web Services services for resale in Manitoba
    must provide a valid Retail Sales Tax ID number for Manitoba. Leave this blank if you do not have a Retail Sales Tax
    ID number in Manitoba or are not purchasing Amazon Web Services services for resale."""

    is_reseller_account: Optional[bool] = Field(default=UNSET, alias="isResellerAccount")
    """The value for this parameter must be true if the provincialSalesTaxId value is provided for a TRN in British
    Columbia, Saskatchewan, or Manitoba provinces. To claim a provincial sales tax (PST) and retail sales tax (RST)
    reseller exemption, you must confirm that purchases from this account were made for resale. Otherwise, remove the
    PST or RST number from the provincialSalesTaxId parameter from your request."""


class CanadaAdditionalInfoDict(TypedDict):
    provincial_sales_tax_id: NotRequired[str]
    canada_quebec_sales_tax_number: NotRequired[str]
    canada_retail_sales_tax_number: NotRequired[str]
    is_reseller_account: NotRequired[bool]
