from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr
from .enums.notification_state import NotificationStateOrStr
from .enums.notification_type_aws_cost_explorer_service_budgets_api import (
    NotificationTypeAwsCostExplorerServiceBudgetsApiOrStr,
)
from .enums.threshold_type import ThresholdTypeOrStr


class Notification(SdkBaseModel):
    notification_type: NotificationTypeAwsCostExplorerServiceBudgetsApiOrStr = Field(alias="NotificationType")
    """Specifies whether the notification is for how much you have spent (ACTUAL) or for how much that you're forecasted
    to spend (FORECASTED)."""

    comparison_operator: ComparisonOperatorOrStr = Field(alias="ComparisonOperator")
    """The comparison that's used for this notification."""

    threshold: float = Field(alias="Threshold")
    """The threshold that's associated with a notification. Thresholds are always a percentage, and many customers find
    value being alerted between 50% - 200% of the budgeted amount. The maximum limit for your threshold is 1,000,000%
    above the budgeted amount."""

    threshold_type: Optional[ThresholdTypeOrStr] = Field(default=UNSET, alias="ThresholdType")
    """The type of threshold for a notification. For ABSOLUTE_VALUE thresholds, Amazon Web Services notifies you when
    you go over or are forecasted to go over your total cost threshold. For PERCENTAGE thresholds, Amazon Web Services
    notifies you when you go over or are forecasted to go over a certain percentage of your forecasted spend. For
    example, if you have a budget for 200 dollars and you have a PERCENTAGE threshold of 80%, Amazon Web Services
    notifies you when you go over 160 dollars."""

    notification_state: Optional[NotificationStateOrStr] = Field(default=UNSET, alias="NotificationState")
    """Specifies whether this notification is in alarm. If a budget notification is in the ALARM state, you passed the
    set threshold for the budget."""


class NotificationDict(TypedDict):
    notification_type: NotificationTypeAwsCostExplorerServiceBudgetsApiOrStr
    comparison_operator: ComparisonOperatorOrStr
    threshold: float
    threshold_type: NotRequired[ThresholdTypeOrStr]
    notification_state: NotRequired[NotificationStateOrStr]
