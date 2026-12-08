from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExemptionCertificate(SdkBaseModel):
    document_name: str = Field(alias="documentName")
    """The exemption certificate file name."""

    document_file: str = Field(alias="documentFile")
    """The exemption certificate file content."""


class ExemptionCertificateDict(TypedDict):
    document_name: str
    document_file: str
