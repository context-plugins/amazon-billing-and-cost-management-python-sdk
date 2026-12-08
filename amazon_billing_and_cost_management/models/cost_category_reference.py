from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_processing_status import CostCategoryProcessingStatus, CostCategoryProcessingStatusDict


class CostCategoryReference(SdkBaseModel):
    cost_category_arn: Optional[str] = Field(default=UNSET, alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    effective_start: Optional[str] = Field(default=UNSET, alias="EffectiveStart")
    """The cost category's effective start date."""

    effective_end: Optional[str] = Field(default=UNSET, alias="EffectiveEnd")
    """The cost category's effective end date."""

    number_of_rules: Optional[int] = Field(default=UNSET, alias="NumberOfRules")
    """The number of rules that are associated with a specific cost category."""

    processing_status: Optional[list[CostCategoryProcessingStatus]] = Field(default=UNSET, alias="ProcessingStatus")
    """The list of processing statuses for Cost Management products for a specific cost category."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """A list of unique cost category values in a specific cost category."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    supported_resource_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedResourceTypes")
    """The resource types supported by a specific cost category."""


class CostCategoryReferenceDict(TypedDict):
    cost_category_arn: NotRequired[str]
    name: NotRequired[str]
    effective_start: NotRequired[str]
    effective_end: NotRequired[str]
    number_of_rules: NotRequired[int]
    processing_status: NotRequired[list[CostCategoryProcessingStatusDict]]
    values: NotRequired[list[str]]
    default_value: NotRequired[str]
    supported_resource_types: NotRequired[list[str]]
