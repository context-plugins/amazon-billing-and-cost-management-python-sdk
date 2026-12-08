from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_filter import NameSavingsPlanFilterOrStr


class SavingsPlanFilter(SdkBaseModel):
    name: Optional[NameSavingsPlanFilterOrStr] = UNSET
    """The filter name."""

    values: Optional[list[str]] = UNSET
    """The filter value."""


class SavingsPlanFilterDict(TypedDict):
    name: NotRequired[NameSavingsPlanFilterOrStr]
    values: NotRequired[list[str]]
