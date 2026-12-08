from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.person_type_georgia_additional_info import PersonTypeGeorgiaAdditionalInfoOrStr


class GeorgiaAdditionalInfo(SdkBaseModel):
    person_type: PersonTypeGeorgiaAdditionalInfoOrStr = Field(alias="personType")
    """The legal person or physical person assigned to this TRN in Georgia."""


class GeorgiaAdditionalInfoDict(TypedDict):
    person_type: PersonTypeGeorgiaAdditionalInfoOrStr
