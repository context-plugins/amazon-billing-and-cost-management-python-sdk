from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReceiverAddress(SdkBaseModel):
    address_line1: Optional[str] = Field(default=UNSET, alias="AddressLine1")
    """The first line of the address."""

    address_line2: Optional[str] = Field(default=UNSET, alias="AddressLine2")
    """The second line of the address, if applicable."""

    address_line3: Optional[str] = Field(default=UNSET, alias="AddressLine3")
    """The third line of the address, if applicable."""

    district_or_county: Optional[str] = Field(default=UNSET, alias="DistrictOrCounty")
    """The district or country the address is located in."""

    city: Optional[str] = Field(default=UNSET, alias="City")
    """The city that the address is in."""

    state_or_region: Optional[str] = Field(default=UNSET, alias="StateOrRegion")
    """The state, region, or province the address is located."""

    country_code: Optional[str] = Field(default=UNSET, alias="CountryCode")
    """The country code for the country the address is in."""

    company_name: Optional[str] = Field(default=UNSET, alias="CompanyName")
    """A unique company name."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """The postal code associated with the address."""


class ReceiverAddressDict(TypedDict):
    address_line1: NotRequired[str]
    address_line2: NotRequired[str]
    address_line3: NotRequired[str]
    district_or_county: NotRequired[str]
    city: NotRequired[str]
    state_or_region: NotRequired[str]
    country_code: NotRequired[str]
    company_name: NotRequired[str]
    postal_code: NotRequired[str]
