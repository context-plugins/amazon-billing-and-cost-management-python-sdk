from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PresentationObject(SdkBaseModel):
    service: str = Field(alias="Service")
    """The service under which the custom line item charges will be presented. Must be a string between 1 and 128
    characters matching the pattern "^[a-zA-Z0-9]+$"."""


class PresentationObjectDict(TypedDict):
    service: str
