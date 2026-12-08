from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmRecommendedActionsValidationExceptionField(SdkBaseModel):
    name: str
    """Provides the name of the field that failed validation."""

    message: str
    """Provides a message explaining why the field failed validation."""


class BcmRecommendedActionsValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
