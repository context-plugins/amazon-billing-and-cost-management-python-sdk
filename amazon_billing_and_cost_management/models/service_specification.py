from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_specification import Ec2Specification, Ec2SpecificationDict


class ServiceSpecification(SdkBaseModel):
    ec2_specification: Optional[Ec2Specification] = Field(default=UNSET, alias="EC2Specification")


class ServiceSpecificationDict(TypedDict):
    ec2_specification: NotRequired[Ec2SpecificationDict]
