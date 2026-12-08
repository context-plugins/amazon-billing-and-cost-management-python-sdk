from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionDetail(SdkBaseModel):
    field_name: str = Field(alias="fieldName")
    """The field name where the invalid entry was detected."""

    message: str
    """A message with the reason for the validation exception error."""


class ValidationExceptionDetailDict(TypedDict):
    field_name: str
    message: str
