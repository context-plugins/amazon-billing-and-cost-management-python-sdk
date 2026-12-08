from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SouthKoreaAdditionalInfo(SdkBaseModel):
    business_representative_name: str = Field(alias="businessRepresentativeName")
    """The business legal name based on the most recently uploaded tax registration certificate."""

    line_of_business: str = Field(alias="lineOfBusiness")
    """Line of business based on the most recently uploaded tax registration certificate."""

    item_of_business: str = Field(alias="itemOfBusiness")
    """Item of business based on the most recently uploaded tax registration certificate."""


class SouthKoreaAdditionalInfoDict(TypedDict):
    business_representative_name: str
    line_of_business: str
    item_of_business: str
