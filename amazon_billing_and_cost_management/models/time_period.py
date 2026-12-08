from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TimePeriod(SdkBaseModel):
    start: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Start")
    """The start date for a budget. If you created your budget and didn't specify a start date, Amazon Web Services
    defaults to the start of your chosen time period (DAILY, MONTHLY, QUARTERLY, ANNUALLY, or CUSTOM). For example, if
    you created your budget on January 24, 2018, chose DAILY, and didn't set a start date, Amazon Web Services set your
    start date to 01/24/18 00:00 UTC. If you chose MONTHLY, Amazon Web Services set your start date to 01/01/18 00:00
    UTC. The defaults are the same for the Billing and Cost Management console and the API. You can change your start
    date with the UpdateBudget opera"""

    end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="End")
    """The end date for a budget. If you didn't specify an end date, Amazon Web Services set your end date to 06/15/87
    00:00 UTC. The defaults are the same for the Billing and Cost Management console and the API. After the end date,
    Amazon Web Services deletes the budget and all the associated notifications and subscribers. You can change your end
    date with the UpdateBudget operation."""


class TimePeriodDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
    end: NotRequired[RFC3339DateTime]
