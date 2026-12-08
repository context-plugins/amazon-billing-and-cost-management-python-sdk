from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2InstanceDetails(SdkBaseModel):
    family: Optional[str] = Field(default=UNSET, alias="Family")
    """The instance family of the recommended reservation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of instance that Amazon Web Services recommends."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the recommended reservation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the recommended reservation."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform of the recommended reservation. The platform is the specific combination of operating system,
    license model, and software on an instance."""

    tenancy: Optional[str] = Field(default=UNSET, alias="Tenancy")
    """Determines whether the recommended reservation is dedicated or shared."""

    current_generation: Optional[bool] = Field(default=UNSET, alias="CurrentGeneration")
    """Determines whether the recommendation is for a current-generation instance."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="SizeFlexEligible")
    """Determines whether the recommended reservation is size flexible."""


class Ec2InstanceDetailsDict(TypedDict):
    family: NotRequired[str]
    instance_type: NotRequired[str]
    region: NotRequired[str]
    availability_zone: NotRequired[str]
    platform: NotRequired[str]
    tenancy: NotRequired[str]
    current_generation: NotRequired[bool]
    size_flex_eligible: NotRequired[bool]
