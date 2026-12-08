from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_type import DocumentTypeOrStr


class ChileAdditionalInfo(SdkBaseModel):
    document_type: Optional[DocumentTypeOrStr] = Field(default=UNSET, alias="documentType")
    """The type of tax document. For Chile, this can be Invoice or Receipt."""

    business_activity: Optional[str] = Field(default=UNSET, alias="businessActivity")
    """The business activity code of the taxpayer in Chile. This must be the activity code shown on your SII (Servicio
    de Impuestos Internos) tax profile. For the list of valid activity codes, see SII activity codes."""


class ChileAdditionalInfoDict(TypedDict):
    document_type: NotRequired[DocumentTypeOrStr]
    business_activity: NotRequired[str]
