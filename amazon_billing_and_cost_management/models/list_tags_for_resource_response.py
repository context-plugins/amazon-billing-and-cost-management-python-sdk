from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_tag import ResourceTag, ResourceTagDict


class ListTagsForResourceResponse(SdkBaseModel):
    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """A list of tag key value pairs that are associated with the resource."""


class ListTagsForResourceResponseDict(TypedDict):
    resource_tags: NotRequired[list[ResourceTagDict]]
