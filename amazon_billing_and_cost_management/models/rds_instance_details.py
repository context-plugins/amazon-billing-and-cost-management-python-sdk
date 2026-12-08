from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsInstanceDetails(SdkBaseModel):
    family: Optional[str] = Field(default=UNSET, alias="Family")
    """The instance family of the recommended reservation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of instance that Amazon Web Services recommends."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the recommended reservation."""

    database_engine: Optional[str] = Field(default=UNSET, alias="DatabaseEngine")
    """The database engine that the recommended reservation supports."""

    database_edition: Optional[str] = Field(default=UNSET, alias="DatabaseEdition")
    """The database edition that the recommended reservation supports."""

    deployment_option: Optional[str] = Field(default=UNSET, alias="DeploymentOption")
    """Determines whether the recommendation is for a reservation in a single Availability Zone or a reservation with a
    backup in a second Availability Zone."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """The license model that the recommended reservation supports."""

    current_generation: Optional[bool] = Field(default=UNSET, alias="CurrentGeneration")
    """Determines whether the recommendation is for a current-generation instance."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="SizeFlexEligible")
    """Determines whether the recommended reservation is size flexible."""

    deployment_model: Optional[str] = Field(default=UNSET, alias="DeploymentModel")
    """Determines whether the recommendation is for a reservation for RDS Custom."""


class RdsInstanceDetailsDict(TypedDict):
    family: NotRequired[str]
    instance_type: NotRequired[str]
    region: NotRequired[str]
    database_engine: NotRequired[str]
    database_edition: NotRequired[str]
    deployment_option: NotRequired[str]
    license_model: NotRequired[str]
    current_generation: NotRequired[bool]
    size_flex_eligible: NotRequired[bool]
    deployment_model: NotRequired[str]
