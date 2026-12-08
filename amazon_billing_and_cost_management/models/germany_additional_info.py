from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GermanyAdditionalInfo(SdkBaseModel):
    economic_identification_number: Optional[str] = Field(default=UNSET, alias="economicIdentificationNumber")
    """The economic identification number (Wirtschafts-Identifikationsnummer, or W-IdNr) in Germany."""

    steuernummer: Optional[str] = UNSET
    """The Steuernummer (tax number issued by the local tax office) in Germany."""


class GermanyAdditionalInfoDict(TypedDict):
    economic_identification_number: NotRequired[str]
    steuernummer: NotRequired[str]
