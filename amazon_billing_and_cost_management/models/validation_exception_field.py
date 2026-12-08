from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the field."""

    message: str
    """The message describing why the field failed validation."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
