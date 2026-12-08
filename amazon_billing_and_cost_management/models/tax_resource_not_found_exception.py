from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxResourceNotFoundException(SdkBaseModel):
    message: str
    error_code: str = Field(alias="errorCode")
    """404"""


class TaxResourceNotFoundExceptionDict(TypedDict):
    message: str
    error_code: str
