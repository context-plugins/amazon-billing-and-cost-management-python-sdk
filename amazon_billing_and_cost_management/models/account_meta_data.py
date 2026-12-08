from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict
from .enums.address_type import AddressTypeOrStr
from .jurisdiction import Jurisdiction, JurisdictionDict


class AccountMetaData(SdkBaseModel):
    account_name: Optional[str] = Field(default=UNSET, alias="accountName")
    """The Amazon Web Services accounts name."""

    seller: Optional[str] = UNSET
    """Seller information associated with the account."""

    address: Optional[Address] = UNSET
    address_type: Optional[AddressTypeOrStr] = Field(default=UNSET, alias="addressType")
    """The type of address associated with the legal profile."""

    address_role_map: Optional[dict[str, Jurisdiction]] = Field(default=UNSET, alias="addressRoleMap")
    """Address roles associated with the account containing country code information."""


class AccountMetaDataDict(TypedDict):
    account_name: NotRequired[str]
    seller: NotRequired[str]
    address: NotRequired[AddressDict]
    address_type: NotRequired[AddressTypeOrStr]
    address_role_map: NotRequired[dict[str, JurisdictionDict]]
