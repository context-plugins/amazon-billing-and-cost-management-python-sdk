from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_optimization_hub_tag import CostOptimizationHubTag, CostOptimizationHubTagDict
from .enums.action_type_filter import ActionTypeFilterOrStr
from .enums.implementation_effort import ImplementationEffortOrStr
from .enums.resource_type import ResourceTypeOrStr


class Filter(SdkBaseModel):
    restart_needed: Optional[bool] = Field(default=UNSET, alias="restartNeeded")
    """Whether or not implementing the recommendation requires a restart."""

    rollback_possible: Optional[bool] = Field(default=UNSET, alias="rollbackPossible")
    """Whether or not implementing the recommendation can be rolled back."""

    implementation_efforts: Optional[list[ImplementationEffortOrStr]] = Field(
        default=UNSET, alias="implementationEfforts"
    )
    """The effort required to implement the recommendation."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="accountIds")
    """The account to which the recommendation applies."""

    regions: Optional[list[str]] = UNSET
    """The Amazon Web Services Region of the resource."""

    resource_types: Optional[list[ResourceTypeOrStr]] = Field(default=UNSET, alias="resourceTypes")
    """The resource type of the recommendation."""

    action_types: Optional[list[ActionTypeFilterOrStr]] = Field(default=UNSET, alias="actionTypes")
    """The type of action you can take by adopting the recommendation."""

    tags: Optional[list[CostOptimizationHubTag]] = UNSET
    """A list of tags assigned to the recommendation."""

    resource_ids: Optional[list[str]] = Field(default=UNSET, alias="resourceIds")
    """The resource ID of the recommendation."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """The Amazon Resource Name (ARN) of the recommendation."""

    recommendation_ids: Optional[list[str]] = Field(default=UNSET, alias="recommendationIds")
    """The IDs for the recommendations."""


class FilterDict(TypedDict):
    restart_needed: NotRequired[bool]
    rollback_possible: NotRequired[bool]
    implementation_efforts: NotRequired[list[ImplementationEffortOrStr]]
    account_ids: NotRequired[list[str]]
    regions: NotRequired[list[str]]
    resource_types: NotRequired[list[ResourceTypeOrStr]]
    action_types: NotRequired[list[ActionTypeFilterOrStr]]
    tags: NotRequired[list[CostOptimizationHubTagDict]]
    resource_ids: NotRequired[list[str]]
    resource_arns: NotRequired[list[str]]
    recommendation_ids: NotRequired[list[str]]
