from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Address(SdkBaseModel):
    address_line1: Optional[str] = Field(default=UNSET, alias="addressLine1")
    """The first line of the address."""

    address_line2: Optional[str] = Field(default=UNSET, alias="addressLine2")
    """The second line of the address, if applicable."""

    address_line3: Optional[str] = Field(default=UNSET, alias="addressLine3")
    """The third line of the address, if applicable. Currently, the Tax Settings API accepts the addressLine3 parameter
    only for Saudi Arabia. When you specify a TRN in Saudi Arabia, you must enter the addressLine3 and specify the
    building number for the address. For example, you might enter 1234."""

    district_or_county: Optional[str] = Field(default=UNSET, alias="districtOrCounty")
    """The district or county the address is located. For addresses in Brazil, this parameter uses the name of the
    neighborhood. When you set a TRN in Brazil, use districtOrCounty for the neighborhood name."""

    city: Optional[str] = UNSET
    """The city that the address is in."""

    state_or_region: Optional[str] = Field(default=UNSET, alias="stateOrRegion")
    """The state, region, or province that the address is located. This field is only required for Canada, India, United
    Arab Emirates, Romania, and Brazil (CPF). It is optional for all other countries. If this is required for tax
    settings, use the same name as shown on the Tax Settings page."""

    postal_code: str = Field(alias="postalCode")
    """The postal code associated with the address."""

    country_code: str = Field(alias="countryCode")
    """The country code for the country that the address is in."""


class AddressDict(TypedDict):
    address_line1: NotRequired[str]
    address_line2: NotRequired[str]
    address_line3: NotRequired[str]
    district_or_county: NotRequired[str]
    city: NotRequired[str]
    state_or_region: NotRequired[str]
    postal_code: str
    country_code: str
