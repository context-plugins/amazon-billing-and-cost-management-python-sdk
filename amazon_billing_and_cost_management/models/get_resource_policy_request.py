from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the billing view resource to which the policy is attached to."""


class GetResourcePolicyRequestDict(TypedDict):
    resource_arn: str
