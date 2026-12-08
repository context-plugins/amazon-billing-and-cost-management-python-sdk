from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxRegistrationDocFile(SdkBaseModel):
    file_name: str = Field(alias="fileName")
    """The tax registration document name."""

    file_content: str = Field(alias="fileContent")
    """The tax registration document content."""


class TaxRegistrationDocFileDict(TypedDict):
    file_name: str
    file_content: str
