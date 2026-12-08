from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsInstanceDetails(SdkBaseModel):
    instance_class: Optional[str] = Field(default=UNSET, alias="InstanceClass")
    """The class of instance that Amazon Web Services recommends."""

    instance_size: Optional[str] = Field(default=UNSET, alias="InstanceSize")
    """The size of instance that Amazon Web Services recommends."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the recommended reservation."""

    current_generation: Optional[bool] = Field(default=UNSET, alias="CurrentGeneration")
    """Determines whether the recommendation is for a current-generation instance."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="SizeFlexEligible")
    """Determines whether the recommended reservation is size flexible."""


class EsInstanceDetailsDict(TypedDict):
    instance_class: NotRequired[str]
    instance_size: NotRequired[str]
    region: NotRequired[str]
    current_generation: NotRequired[bool]
    size_flex_eligible: NotRequired[bool]
