from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetResourcePolicyResponse(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the billing view resource to which the policy is attached to."""

    policy: Optional[str] = UNSET
    """The resource-based policy document attached to the resource in JSON format."""


class GetResourcePolicyResponseDict(TypedDict):
    resource_arn: str
    policy: NotRequired[str]
