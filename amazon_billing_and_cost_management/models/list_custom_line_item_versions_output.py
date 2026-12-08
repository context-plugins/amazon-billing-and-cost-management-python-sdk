from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_version_list_element import (
    CustomLineItemVersionListElement,
    CustomLineItemVersionListElementDict,
)


class ListCustomLineItemVersionsOutput(SdkBaseModel):
    custom_line_item_versions: Optional[list[CustomLineItemVersionListElement]] = Field(
        default=UNSET, alias="CustomLineItemVersions"
    )
    """A list of CustomLineItemVersionListElements that are received."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to retrieve custom line item versions."""


class ListCustomLineItemVersionsOutputDict(TypedDict):
    custom_line_item_versions: NotRequired[list[CustomLineItemVersionListElementDict]]
    next_token: NotRequired[str]
