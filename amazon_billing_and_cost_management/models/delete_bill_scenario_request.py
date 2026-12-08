from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBillScenarioRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill scenario to delete."""


class DeleteBillScenarioRequestDict(TypedDict):
    identifier: str
