from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MexicoAdditionalInfo(SdkBaseModel):
    tax_regime: Optional[str] = Field(default=UNSET, alias="taxRegime")
    """The SAT-assigned tax regime code for your business in Mexico. Must be a 3-digit number (for example, 601 for
    General de Ley Personas Morales)."""

    tax_regime_full_name: Optional[str] = Field(default=UNSET, alias="taxRegimeFullName")
    """The full name of the SAT tax regime associated with your business in Mexico."""

    cfdi_usage_code: Optional[str] = Field(default=UNSET, alias="cfdiUsageCode")
    """The SAT CFDI usage code that identifies the purpose of the invoice in Mexico (for example, G01 for goods
    acquisition, S01 for no tax effects)."""


class MexicoAdditionalInfoDict(TypedDict):
    tax_regime: NotRequired[str]
    tax_regime_full_name: NotRequired[str]
    cfdi_usage_code: NotRequired[str]
