from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequestUntagResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The tag keys."""


class UntagResourceRequestUntagResourceDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
