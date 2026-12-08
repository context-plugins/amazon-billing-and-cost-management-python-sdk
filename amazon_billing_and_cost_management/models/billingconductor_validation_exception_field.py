from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingconductorValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The field name."""

    message: str = Field(alias="Message")
    """The message describing why the field failed validation."""


class BillingconductorValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
