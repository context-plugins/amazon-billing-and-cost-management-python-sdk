from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteQueuedSavingsPlanRequest(SdkBaseModel):
    savings_plan_id: str = Field(alias="savingsPlanId")
    """The ID of the Savings Plan."""


class DeleteQueuedSavingsPlanRequestDict(TypedDict):
    savings_plan_id: str
