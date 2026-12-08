from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_tag import ResourceTag, ResourceTagDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see ResourceTag."""

    resource_tags: list[ResourceTag] = Field(alias="ResourceTags")
    """A list of tag key-value pairs to be added to the resource. Each tag consists of a key and a value, and each key
    must be unique for the resource. The following restrictions apply to resource tags: Although the maximum number of
    array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for
    Amazon Web Services use The maximum length of a key is 128 characters The maximum length of a value is 256
    characters Keys and values can only contain alphanumeric characters, spaces, and any of the following: _.:/=+@- Keys
    and values are case sensitive Keys and"""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    resource_tags: list[ResourceTagDict]
