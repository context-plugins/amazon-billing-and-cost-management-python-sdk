from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaxInheritanceDetails(SdkBaseModel):
    parent_entity_id: Optional[str] = Field(default=UNSET, alias="parentEntityId")
    """Tax inheritance parent account information associated with the account."""

    inheritance_obtained_reason: Optional[str] = Field(default=UNSET, alias="inheritanceObtainedReason")
    """Tax inheritance reason information associated with the account."""


class TaxInheritanceDetailsDict(TypedDict):
    parent_entity_id: NotRequired[str]
    inheritance_obtained_reason: NotRequired[str]
