from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RefreshCadence(SdkBaseModel):
    frequency: Literal["SYNCHRONOUS"] = Field(default="SYNCHRONOUS", alias="Frequency")
    """The frequency that data exports are updated. The export refreshes each time the source data updates, up to three
    times daily."""


class RefreshCadenceDict(TypedDict):
    frequency: Literal["SYNCHRONOUS"]
