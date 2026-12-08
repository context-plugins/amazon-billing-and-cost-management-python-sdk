from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the parameter that caused a ValidationException error."""


class TaxValidationExceptionFieldDict(TypedDict):
    name: str
