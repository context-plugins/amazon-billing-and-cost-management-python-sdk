from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagResourceRequestTagResource(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    tags: dict[str, str]
    """One or more tags. For example, { "tags": {"key1":"value1", "key2":"value2"} }."""


class TagResourceRequestTagResourceDict(TypedDict):
    resource_arn: str
    tags: dict[str, str]
