from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .action_threshold import ActionThreshold, ActionThresholdDict
from .budgets_subscriber import BudgetsSubscriber, BudgetsSubscriberDict
from .definition import Definition, DefinitionDict
from .enums.action_type import ActionTypeOrStr
from .enums.approval_model import ApprovalModelOrStr
from .enums.notification_type import NotificationTypeOrStr
from .enums.status_aws_cost_explorer_service_budget_actions_api import StatusAwsCostExplorerServiceBudgetActionsApiOrStr


class Action(SdkBaseModel):
    action_id: str = Field(alias="ActionId")
    """A system-generated universally unique identifier (UUID) for the action."""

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

    status: StatusAwsCostExplorerServiceBudgetActionsApiOrStr = Field(alias="Status")
    """The status of the action."""

    subscribers: list[BudgetsSubscriber] = Field(alias="Subscribers")


class ActionDict(TypedDict):
    action_id: str
    budget_name: str
    notification_type: NotificationTypeOrStr
    action_type: ActionTypeOrStr
    action_threshold: ActionThresholdDict
    definition: DefinitionDict
    execution_role_arn: str
    approval_model: ApprovalModelOrStr
    status: StatusAwsCostExplorerServiceBudgetActionsApiOrStr
    subscribers: list[BudgetsSubscriberDict]
