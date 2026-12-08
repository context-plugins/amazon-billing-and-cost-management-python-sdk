from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_malformed_token import ErrorCodeMalformedTokenOrStr
from .tax_validation_exception_field import TaxValidationExceptionField, TaxValidationExceptionFieldDict


class TaxValidationExceptionError(SdkBaseModel):
    message: str
    error_code: ErrorCodeMalformedTokenOrStr = Field(alias="errorCode")
    """400"""

    field_list: Optional[list[TaxValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """400"""


class TaxValidationExceptionErrorDict(TypedDict):
    message: str
    error_code: ErrorCodeMalformedTokenOrStr
    field_list: NotRequired[list[TaxValidationExceptionFieldDict]]
