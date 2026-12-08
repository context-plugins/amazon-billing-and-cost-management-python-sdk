from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.member_account_discount_visibility import MemberAccountDiscountVisibilityOrStr
from .enums.savings_estimation_mode import SavingsEstimationModeOrStr
from .preferred_commitment import PreferredCommitment, PreferredCommitmentDict


class GetPreferencesResponse(SdkBaseModel):
    savings_estimation_mode: Optional[SavingsEstimationModeOrStr] = Field(default=UNSET, alias="savingsEstimationMode")
    """Retrieves the status of the "savings estimation mode" preference."""

    member_account_discount_visibility: Optional[MemberAccountDiscountVisibilityOrStr] = Field(
        default=UNSET, alias="memberAccountDiscountVisibility"
    )
    """Retrieves the status of the "member account discount visibility" preference."""

    preferred_commitment: Optional[PreferredCommitment] = Field(default=UNSET, alias="preferredCommitment")


class GetPreferencesResponseDict(TypedDict):
    savings_estimation_mode: NotRequired[SavingsEstimationModeOrStr]
    member_account_discount_visibility: NotRequired[MemberAccountDiscountVisibilityOrStr]
    preferred_commitment: NotRequired[PreferredCommitmentDict]
