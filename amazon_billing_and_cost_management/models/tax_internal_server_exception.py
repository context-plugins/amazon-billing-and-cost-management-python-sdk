from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxInternalServerException(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """500"""


class TaxInternalServerExceptionDict(TypedDict):
    message: str
    error_code: str
