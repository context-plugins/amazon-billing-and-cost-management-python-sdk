from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """404"""


class TaxResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    error_code: str
