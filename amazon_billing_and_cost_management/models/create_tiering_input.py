from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_free_tier_config import CreateFreeTierConfig, CreateFreeTierConfigDict
from .custom_tier import CustomTier, CustomTierDict


class CreateTieringInput(SdkBaseModel):
    free_tier: Optional[CreateFreeTierConfig] = Field(default=UNSET, alias="FreeTier")
    custom_tiers: Optional[list[CustomTier]] = Field(default=UNSET, alias="CustomTiers")
    """The set of custom tiers for the pricing rule."""


class CreateTieringInputDict(TypedDict):
    free_tier: NotRequired[CreateFreeTierConfigDict]
    custom_tiers: NotRequired[list[CustomTierDict]]
