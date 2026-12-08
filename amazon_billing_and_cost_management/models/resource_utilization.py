from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_resource_utilization import Ec2ResourceUtilization, Ec2ResourceUtilizationDict


class ResourceUtilization(SdkBaseModel):
    ec2_resource_utilization: Optional[Ec2ResourceUtilization] = Field(default=UNSET, alias="EC2ResourceUtilization")


class ResourceUtilizationDict(TypedDict):
    ec2_resource_utilization: NotRequired[Ec2ResourceUtilizationDict]
