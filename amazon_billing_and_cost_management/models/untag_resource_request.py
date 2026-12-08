from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see ResourceTag."""

    resource_tag_keys: list[str] = Field(alias="ResourceTagKeys")
    """A list of tag keys associated with tags that need to be removed from the resource. If you specify a tag key that
    doesn't exist, it's ignored. Although the maximum number of array members is 200, user-tag maximum is 50. The
    remaining are reserved for Amazon Web Services use."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    resource_tag_keys: list[str]
