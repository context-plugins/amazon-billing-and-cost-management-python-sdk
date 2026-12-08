from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReturnSavingsPlanRequest(SdkBaseModel):
    savings_plan_id: str = Field(alias="savingsPlanId")
    """The ID of the Savings Plan."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class ReturnSavingsPlanRequestDict(TypedDict):
    savings_plan_id: str
    client_token: NotRequired[str]
