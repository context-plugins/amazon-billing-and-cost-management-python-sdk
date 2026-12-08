from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBillScenarioRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill scenario to retrieve."""


class GetBillScenarioRequestDict(TypedDict):
    identifier: str
