from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_cost_allocation_tag_status_entry import StatusCostAllocationTagStatusEntryOrStr
from .enums.type_aws_cost_explorer_service_tags_api import TypeAwsCostExplorerServiceTagsApiOrStr


class CostAllocationTag(SdkBaseModel):
    tag_key: str = Field(alias="TagKey")
    """The key for the cost allocation tag."""

    type_: TypeAwsCostExplorerServiceTagsApiOrStr = Field(alias="Type")
    """The type of cost allocation tag. You can use AWSGenerated or UserDefined type tags. AWSGenerated type tags are
    tags that Amazon Web Services defines and applies to support Amazon Web Services resources for cost allocation
    purposes. UserDefined type tags are tags that you define, create, and apply to resources."""

    status: StatusCostAllocationTagStatusEntryOrStr = Field(alias="Status")
    """The status of a cost allocation tag."""

    last_updated_date: Optional[str] = Field(default=UNSET, alias="LastUpdatedDate")
    """The last date that the tag was either activated or deactivated."""

    last_used_date: Optional[str] = Field(default=UNSET, alias="LastUsedDate")
    """The last month that the tag was used on an Amazon Web Services resource."""


class CostAllocationTagDict(TypedDict):
    tag_key: str
    type_: TypeAwsCostExplorerServiceTagsApiOrStr
    status: StatusCostAllocationTagStatusEntryOrStr
    last_updated_date: NotRequired[str]
    last_used_date: NotRequired[str]
