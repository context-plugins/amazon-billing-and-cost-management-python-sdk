from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language_code import LanguageCodeOrStr


class GetAccountActivityRequest(SdkBaseModel):
    activity_id: str = Field(alias="activityId")
    """A unique identifier that identifies the activity."""

    language_code: Optional[LanguageCodeOrStr] = Field(default=UNSET, alias="languageCode")
    """The language code used to return translated title and description fields."""


class GetAccountActivityRequestDict(TypedDict):
    activity_id: str
    language_code: NotRequired[LanguageCodeOrStr]
