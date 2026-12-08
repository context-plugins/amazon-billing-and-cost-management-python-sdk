from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddSavingsPlanAction(SdkBaseModel):
    savings_plan_offering_id: Optional[str] = Field(default=UNSET, alias="savingsPlanOfferingId")
    """The ID of the Savings Plan offering to add. For more information, see DescribeSavingsPlansOfferings."""

    commitment: Optional[float] = UNSET
    """The hourly commitment, in the same currency of the savingsPlanOfferingId. This is a value between 0.001 and 1
    million. You cannot specify more than five digits after the decimal point."""


class AddSavingsPlanActionDict(TypedDict):
    savings_plan_offering_id: NotRequired[str]
    commitment: NotRequired[float]
