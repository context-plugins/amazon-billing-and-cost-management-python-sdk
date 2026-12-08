from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnknownSubscriptionException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class UnknownSubscriptionExceptionDict(TypedDict):
    message: NotRequired[str]
