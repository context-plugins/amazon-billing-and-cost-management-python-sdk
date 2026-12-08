from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_meta_data import AccountMetaData, AccountMetaDataDict
from .tax_inheritance_details import TaxInheritanceDetails, TaxInheritanceDetailsDict
from .tax_registration_with_jurisdiction import TaxRegistrationWithJurisdiction, TaxRegistrationWithJurisdictionDict


class AccountDetails(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """List of unique account identifiers."""

    tax_registration: Optional[TaxRegistrationWithJurisdiction] = Field(default=UNSET, alias="taxRegistration")
    tax_inheritance_details: Optional[TaxInheritanceDetails] = Field(default=UNSET, alias="taxInheritanceDetails")
    account_meta_data: Optional[AccountMetaData] = Field(default=UNSET, alias="accountMetaData")


class AccountDetailsDict(TypedDict):
    account_id: NotRequired[str]
    tax_registration: NotRequired[TaxRegistrationWithJurisdictionDict]
    tax_inheritance_details: NotRequired[TaxInheritanceDetailsDict]
    account_meta_data: NotRequired[AccountMetaDataDict]
