from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElastiCacheInstanceDetails(SdkBaseModel):
    family: Optional[str] = Field(default=UNSET, alias="Family")
    """The instance family of the recommended reservation."""

    node_type: Optional[str] = Field(default=UNSET, alias="NodeType")
    """The type of node that Amazon Web Services recommends."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the recommended reservation."""

    product_description: Optional[str] = Field(default=UNSET, alias="ProductDescription")
    """The description of the recommended reservation."""

    current_generation: Optional[bool] = Field(default=UNSET, alias="CurrentGeneration")
    """Determines whether the recommendation is for a current generation instance."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="SizeFlexEligible")
    """Determines whether the recommended reservation is size flexible."""


class ElastiCacheInstanceDetailsDict(TypedDict):
    family: NotRequired[str]
    node_type: NotRequired[str]
    region: NotRequired[str]
    product_description: NotRequired[str]
    current_generation: NotRequired[bool]
    size_flex_eligible: NotRequired[bool]
