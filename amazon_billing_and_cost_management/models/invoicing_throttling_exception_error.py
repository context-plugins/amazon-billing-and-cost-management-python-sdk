from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvoicingThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class InvoicingThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
