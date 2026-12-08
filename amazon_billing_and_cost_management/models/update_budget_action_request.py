from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_threshold import ActionThreshold, ActionThresholdDict
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .definition import Definition, DefinitionDict
from .enums.approval_model import ApprovalModelOrStr
from .enums.notification_type import NotificationTypeOrStr


class UpdateBudgetActionRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    budget_name: str = Field(alias="BudgetName")
    action_id: str = Field(alias="ActionId")
    """A system-generated universally unique identifier (UUID) for the action."""

    notification_type: Optional[NotificationTypeOrStr] = Field(default=UNSET, alias="NotificationType")
    action_threshold: Optional[ActionThreshold] = Field(default=UNSET, alias="ActionThreshold")
    definition: Optional[Definition] = Field(default=UNSET, alias="Definition")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The role passed for action execution and reversion. Roles and actions must be in the same account."""

    approval_model: Optional[ApprovalModelOrStr] = Field(default=UNSET, alias="ApprovalModel")
    """This specifies if the action needs manual or automatic approval."""

    subscribers: Optional[list[BudgetsSubscriber]] = Field(default=UNSET, alias="Subscribers")


class UpdateBudgetActionRequestDict(TypedDict):
    account_id: str
    budget_name: str
    action_id: str
    notification_type: NotRequired[NotificationTypeOrStr]
    action_threshold: NotRequired[ActionThresholdDict]
    definition: NotRequired[DefinitionDict]
    execution_role_arn: NotRequired[str]
    approval_model: NotRequired[ApprovalModelOrStr]
    subscribers: NotRequired[list[BudgetsSubscriberDict]]
