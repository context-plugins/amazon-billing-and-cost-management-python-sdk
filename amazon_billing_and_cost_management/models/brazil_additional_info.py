from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BrazilAdditionalInfo(SdkBaseModel):
    ccm_code: Optional[str] = Field(default=UNSET, alias="ccmCode")
    """The Cadastro de Contribuintes Mobiliários (CCM) code for your TRN in Brazil. This only applies for a CNPJ tax
    type for the São Paulo municipality."""

    legal_nature_code: Optional[str] = Field(default=UNSET, alias="legalNatureCode")
    """Legal nature of business, based on your TRN in Brazil. This only applies for a CNPJ tax type."""


class BrazilAdditionalInfoDict(TypedDict):
    ccm_code: NotRequired[str]
    legal_nature_code: NotRequired[str]
