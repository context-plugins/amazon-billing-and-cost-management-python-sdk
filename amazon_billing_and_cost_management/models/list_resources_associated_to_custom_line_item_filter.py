from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.relationship import RelationshipOrStr


class ListResourcesAssociatedToCustomLineItemFilter(SdkBaseModel):
    relationship: Optional[RelationshipOrStr] = Field(default=UNSET, alias="Relationship")
    """The type of relationship between the custom line item and the associated resource."""


class ListResourcesAssociatedToCustomLineItemFilterDict(TypedDict):
    relationship: NotRequired[RelationshipOrStr]
