from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CaseCreationLimitExceededException(SdkBaseModel):
    message: str


class CaseCreationLimitExceededExceptionDict(TypedDict):
    message: str
