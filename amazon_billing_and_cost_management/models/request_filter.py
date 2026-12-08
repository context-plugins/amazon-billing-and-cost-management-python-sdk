from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_filter import ActionFilter, ActionFilterDict


class RequestFilter(SdkBaseModel):
    actions: Optional[list[ActionFilter]] = UNSET
    """A list of action filters that define criteria for filtering results. Each filter specifies a key, match option,
    and corresponding values to filter on."""


class RequestFilterDict(TypedDict):
    actions: NotRequired[list[ActionFilterDict]]
