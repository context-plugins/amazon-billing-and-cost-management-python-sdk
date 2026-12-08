from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EgyptAdditionalInfo(SdkBaseModel):
    unique_identification_number: Optional[str] = Field(default=UNSET, alias="uniqueIdentificationNumber")
    """The unique identification number provided by the Egypt Tax Authority."""

    unique_identification_number_expiration_date: Optional[str] = Field(
        default=UNSET, alias="uniqueIdentificationNumberExpirationDate"
    )
    """The expiration date of the unique identification number provided by the Egypt Tax Authority."""


class EgyptAdditionalInfoDict(TypedDict):
    unique_identification_number: NotRequired[str]
    unique_identification_number_expiration_date: NotRequired[str]
