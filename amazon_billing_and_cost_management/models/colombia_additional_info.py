from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ColombiaAdditionalInfo(SdkBaseModel):
    responsibility_codes: Optional[list[str]] = Field(default=UNSET, alias="responsibilityCodes")
    """The DIAN fiscal responsibility codes from Box 53 of the RUT document (for example, 48 for value-added tax (VAT)
    responsibility)."""

    taxpayer_type_code: Optional[str] = Field(default=UNSET, alias="taxpayerTypeCode")
    """The taxpayer category from Box 24 of the RUT document (1 for a legal entity, 2 for a natural person)."""

    issue_date: Optional[str] = Field(default=UNSET, alias="issueDate")
    """The issue date of the RUT document from Box 61, in YYYY-MM-DD format."""


class ColombiaAdditionalInfoDict(TypedDict):
    responsibility_codes: NotRequired[list[str]]
    taxpayer_type_code: NotRequired[str]
    issue_date: NotRequired[str]
