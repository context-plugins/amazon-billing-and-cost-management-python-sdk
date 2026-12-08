from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavingsplansResourceNotFoundException(SdkBaseModel):
    message: str


class SavingsplansResourceNotFoundExceptionDict(TypedDict):
    message: str
