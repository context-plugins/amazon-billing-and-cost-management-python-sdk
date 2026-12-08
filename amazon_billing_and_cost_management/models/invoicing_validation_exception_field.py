from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingValidationExceptionField(SdkBaseModel):
    name: str
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""

    message: str
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class InvoicingValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
