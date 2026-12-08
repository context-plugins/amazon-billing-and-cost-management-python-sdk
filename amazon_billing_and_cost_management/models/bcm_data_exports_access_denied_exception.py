from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDataExportsAccessDeniedException(SdkBaseModel):
    message: str = Field(alias="Message")


class BcmDataExportsAccessDeniedExceptionDict(TypedDict):
    message: str
