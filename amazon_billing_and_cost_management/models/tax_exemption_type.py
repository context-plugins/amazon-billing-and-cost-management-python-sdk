from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authority import Authority, AuthorityDict


class TaxExemptionType(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The tax exemption's type display name."""

    description: Optional[str] = UNSET
    """The tax exemption's type description."""

    applicable_jurisdictions: Optional[list[Authority]] = Field(default=UNSET, alias="applicableJurisdictions")
    """The tax exemption's applicable jurisdictions."""


class TaxExemptionTypeDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    applicable_jurisdictions: NotRequired[list[AuthorityDict]]
