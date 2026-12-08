from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MonacoAdditionalInfo(SdkBaseModel):
    business_number: str = Field(alias="businessNumber")
    """The business number for the company in Monaco. Can be up to 12 alphanumeric characters."""


class MonacoAdditionalInfoDict(TypedDict):
    business_number: str
