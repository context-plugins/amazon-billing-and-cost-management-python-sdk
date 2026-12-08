from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.ukraine_trn_type import UkraineTrnTypeOrStr


class UkraineAdditionalInfo(SdkBaseModel):
    ukraine_trn_type: UkraineTrnTypeOrStr = Field(alias="ukraineTrnType")
    """The tax registration type."""


class UkraineAdditionalInfoDict(TypedDict):
    ukraine_trn_type: UkraineTrnTypeOrStr
