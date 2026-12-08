from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxConflictExceptionError(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """409"""


class TaxConflictExceptionErrorDict(TypedDict):
    message: str
    error_code: str
