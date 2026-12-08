from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxInternalServerExceptionError(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """500"""


class TaxInternalServerExceptionErrorDict(TypedDict):
    message: str
    error_code: str
