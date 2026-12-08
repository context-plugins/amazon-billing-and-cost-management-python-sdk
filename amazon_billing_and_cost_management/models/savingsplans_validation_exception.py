from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavingsplansValidationException(SdkBaseModel):
    message: str


class SavingsplansValidationExceptionDict(TypedDict):
    message: str
