from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.person_type import PersonTypeOrStr


class KenyaAdditionalInfo(SdkBaseModel):
    person_type: PersonTypeOrStr = Field(alias="personType")
    """The legal person or physical person assigned to this TRN in Kenya."""


class KenyaAdditionalInfoDict(TypedDict):
    person_type: PersonTypeOrStr
