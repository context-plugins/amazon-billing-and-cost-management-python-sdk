from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.registration_type_spain_additional_info import RegistrationTypeSpainAdditionalInfoOrStr


class SpainAdditionalInfo(SdkBaseModel):
    registration_type: RegistrationTypeSpainAdditionalInfoOrStr = Field(alias="registrationType")
    """The registration type in Spain."""


class SpainAdditionalInfoDict(TypedDict):
    registration_type: RegistrationTypeSpainAdditionalInfoOrStr
