from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Jurisdiction(SdkBaseModel):
    state_or_region: Optional[str] = Field(default=UNSET, alias="stateOrRegion")
    """The state, region, or province associated with the country of the jurisdiction, if applicable."""

    country_code: str = Field(alias="countryCode")
    """The country code of the jurisdiction."""


class JurisdictionDict(TypedDict):
    state_or_region: NotRequired[str]
    country_code: str
