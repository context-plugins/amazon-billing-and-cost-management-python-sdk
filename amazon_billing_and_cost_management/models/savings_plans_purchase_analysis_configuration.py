from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.account_scope import AccountScopeOrStr
from .enums.analysis_type import AnalysisTypeOrStr
from .savings_plans import SavingsPlans, SavingsPlansDict


class SavingsPlansPurchaseAnalysisConfiguration(SdkBaseModel):
    account_scope: Optional[AccountScopeOrStr] = Field(default=UNSET, alias="AccountScope")
    """The account scope that you want your analysis for."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account that the analysis is for."""

    analysis_type: AnalysisTypeOrStr = Field(alias="AnalysisType")
    """The type of analysis."""

    savings_plans_to_add: list[SavingsPlans] = Field(alias="SavingsPlansToAdd")
    """Savings Plans to include in the analysis."""

    savings_plans_to_exclude: Optional[list[str]] = Field(default=UNSET, alias="SavingsPlansToExclude")
    """Savings Plans to exclude from the analysis."""

    look_back_time_period: DateInterval = Field(alias="LookBackTimePeriod")
    savings_plans_target_coverage: Optional[int] = Field(default=UNSET, alias="SavingsPlansTargetCoverage")
    """Specifies the target Savings Plans coverage as a percentage from 10 to 100. This field is required when
    AnalysisType is TARGET_AVERAGE_COVERAGE. It defines the target average hourly coverage that the recommended Savings
    Plans commitment should achieve over the lookback period."""


class SavingsPlansPurchaseAnalysisConfigurationDict(TypedDict):
    account_scope: NotRequired[AccountScopeOrStr]
    account_id: NotRequired[str]
    analysis_type: AnalysisTypeOrStr
    savings_plans_to_add: list[SavingsPlansDict]
    savings_plans_to_exclude: NotRequired[list[str]]
    look_back_time_period: DateIntervalDict
    savings_plans_target_coverage: NotRequired[int]
