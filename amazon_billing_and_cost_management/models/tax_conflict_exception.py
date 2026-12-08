from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxConflictException(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """409"""


class TaxConflictExceptionDict(TypedDict):
    message: str
    error_code: str
