from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_resource_details import Ec2ResourceDetails, Ec2ResourceDetailsDict


class ResourceDetails(SdkBaseModel):
    ec2_resource_details: Optional[Ec2ResourceDetails] = Field(default=UNSET, alias="EC2ResourceDetails")


class ResourceDetailsDict(TypedDict):
    ec2_resource_details: NotRequired[Ec2ResourceDetailsDict]
