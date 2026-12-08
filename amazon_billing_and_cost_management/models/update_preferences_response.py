from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_account_discount_visibility_update_preferences_response import (
    MemberAccountDiscountVisibilityUpdatePreferencesResponseOrStr,
)
from .enums.savings_estimation_mode_update_preferences_response import (
    SavingsEstimationModeUpdatePreferencesResponseOrStr,
)
from .preferred_commitment import PreferredCommitment, PreferredCommitmentDict


class UpdatePreferencesResponse(SdkBaseModel):
    savings_estimation_mode: Optional[SavingsEstimationModeUpdatePreferencesResponseOrStr] = Field(
        default=UNSET, alias="savingsEstimationMode"
    )
    """Shows the status of the "savings estimation mode" preference."""

    member_account_discount_visibility: Optional[MemberAccountDiscountVisibilityUpdatePreferencesResponseOrStr] = Field(
        default=UNSET, alias="memberAccountDiscountVisibility"
    )
    """Shows the status of the "member account discount visibility" preference."""

    preferred_commitment: Optional[PreferredCommitment] = Field(default=UNSET, alias="preferredCommitment")


class UpdatePreferencesResponseDict(TypedDict):
    savings_estimation_mode: NotRequired[SavingsEstimationModeUpdatePreferencesResponseOrStr]
    member_account_discount_visibility: NotRequired[MemberAccountDiscountVisibilityUpdatePreferencesResponseOrStr]
    preferred_commitment: NotRequired[PreferredCommitmentDict]
