from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingconductorAccessDeniedException(SdkBaseModel):
    message: str = Field(alias="Message")


class BillingconductorAccessDeniedExceptionDict(TypedDict):
    message: str
