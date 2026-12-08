from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EstoniaAdditionalInfo(SdkBaseModel):
    registry_commercial_code: str = Field(alias="registryCommercialCode")
    """Registry commercial code (RCC) for your TRN in Estonia. This value is an eight-numeric string, such as
    12345678."""


class EstoniaAdditionalInfoDict(TypedDict):
    registry_commercial_code: str
