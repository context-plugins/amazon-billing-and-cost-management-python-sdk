from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoicingThrottlingException(SdkBaseModel):
    message: Optional[str] = UNSET


class InvoicingThrottlingExceptionDict(TypedDict):
    message: NotRequired[str]
