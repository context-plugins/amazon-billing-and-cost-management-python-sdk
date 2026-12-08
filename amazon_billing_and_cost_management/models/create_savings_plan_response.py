from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSavingsPlanResponse(SdkBaseModel):
    savings_plan_id: Optional[str] = Field(default=UNSET, alias="savingsPlanId")
    """The ID of the Savings Plan."""


class CreateSavingsPlanResponseDict(TypedDict):
    savings_plan_id: NotRequired[str]
