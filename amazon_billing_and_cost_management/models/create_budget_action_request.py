from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_threshold import ActionThreshold, ActionThresholdDict
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .definition import Definition, DefinitionDict
from .enums.action_type import ActionTypeOrStr
from .enums.approval_model import ApprovalModelOrStr
from .enums.notification_type import NotificationTypeOrStr
from .resource_tag import ResourceTag, ResourceTagDict


class CreateBudgetActionRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    notification_type: NotificationTypeOrStr = Field(alias="NotificationType")
    action_type: ActionTypeOrStr = Field(alias="ActionType")
    """The type of action. This defines the type of tasks that can be carried out by this action. This field also
    determines the format for definition."""

    action_threshold: ActionThreshold = Field(alias="ActionThreshold")
    definition: Definition = Field(alias="Definition")
    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """The role passed for action execution and reversion. Roles and actions must be in the same account."""

    approval_model: ApprovalModelOrStr = Field(alias="ApprovalModel")
    """This specifies if the action needs manual or automatic approval."""

    subscribers: list[BudgetsSubscriber] = Field(alias="Subscribers")
    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An optional list of tags to associate with the specified budget action. Each tag consists of a key and a value,
    and each key must be unique for the resource."""


class CreateBudgetActionRequestDict(TypedDict):
    account_id: str
    budget_name: str
    notification_type: NotificationTypeOrStr
    action_type: ActionTypeOrStr
    action_threshold: ActionThresholdDict
    definition: DefinitionDict
    execution_role_arn: str
    approval_model: ApprovalModelOrStr
    subscribers: list[BudgetsSubscriberDict]
    resource_tags: NotRequired[list[ResourceTagDict]]
