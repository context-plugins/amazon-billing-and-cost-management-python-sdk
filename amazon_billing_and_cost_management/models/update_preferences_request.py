from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_account_discount_visibility_update_preferences_request import (
    MemberAccountDiscountVisibilityUpdatePreferencesRequestOrStr,
)
from .enums.savings_estimation_mode_update_preferences_request import SavingsEstimationModeUpdatePreferencesRequestOrStr
from .preferred_commitment import PreferredCommitment, PreferredCommitmentDict


class UpdatePreferencesRequest(SdkBaseModel):
    savings_estimation_mode: Optional[SavingsEstimationModeUpdatePreferencesRequestOrStr] = Field(
        default=UNSET, alias="savingsEstimationMode"
    )
    """Sets the "savings estimation mode" preference."""

    member_account_discount_visibility: Optional[MemberAccountDiscountVisibilityUpdatePreferencesRequestOrStr] = Field(
        default=UNSET, alias="memberAccountDiscountVisibility"
    )
    """Sets the "member account discount visibility" preference."""

    preferred_commitment: Optional[PreferredCommitment] = Field(default=UNSET, alias="preferredCommitment")


class UpdatePreferencesRequestDict(TypedDict):
    savings_estimation_mode: NotRequired[SavingsEstimationModeUpdatePreferencesRequestOrStr]
    member_account_discount_visibility: NotRequired[MemberAccountDiscountVisibilityUpdatePreferencesRequestOrStr]
    preferred_commitment: NotRequired[PreferredCommitmentDict]
