from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_dimension_values import KeyDimensionValuesOrStr
from .enums.match_option_absent import MatchOptionAbsentOrStr


class DimensionValuesAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    key: Optional[KeyDimensionValuesOrStr] = Field(default=UNSET, alias="Key")
    """The names of the metadata types that you can use to filter and group your results. For example, AZ returns a list
    of Availability Zones. Not all dimensions are supported in each API. Refer to the documentation for each specific
    API to see what is supported. LINKED_ACCOUNT_NAME and SERVICE_CODE can only be used in CostCategoryRule.
    ANOMALY_TOTAL_IMPACT_ABSOLUTE and ANOMALY_TOTAL_IMPACT_PERCENTAGE can only be used in AnomalySubscriptions. Use
    PRODUCT_ATTRIBUTE only as the Dimension in GetDimensionValues. To filter or group by product attributes, use the
    ProductAttributes field of Expression or t"""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The metadata values that you can use to filter and group your results. You can use GetDimensionValues to find
    specific values."""

    match_options: Optional[list[MatchOptionAbsentOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results. MatchOptions is only applicable for actions related to
    cost category and Anomaly Subscriptions. Refer to the documentation for each specific API to see what is supported.
    The default values for MatchOptions are EQUALS and CASE_SENSITIVE."""


class DimensionValuesAwsCostExplorerServiceOperationsApiDict(TypedDict):
    key: NotRequired[KeyDimensionValuesOrStr]
    values: NotRequired[list[str]]
    match_options: NotRequired[list[MatchOptionAbsentOrStr]]
