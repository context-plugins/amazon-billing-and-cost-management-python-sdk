from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_absent import MatchOptionAbsentOrStr


class ProductAttributeValuesAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    key: str = Field(alias="Key")
    """The name of the product attribute, such as model. The keys that are available depend on the service. For the keys
    of each supported service, see ProductAttributeValues . Keys are case-sensitive. A key that doesn't exist doesn't
    return an error: EQUALS matches no costs, and ABSENT matches all costs of supported services."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The specific values of the product attribute, such as Claude Sonnet 5 for the model key. Values are matched
    exactly, including case. To list the values of a key, use GetDimensionValues with Dimension set to PRODUCT_ATTRIBUTE
    and DimensionKey set to the key. To match costs that have no value for the key, set MatchOptions to ABSENT and omit
    Values. Otherwise, Values is required."""

    match_options: Optional[list[MatchOptionAbsentOrStr]] = Field(default=UNSET, alias="MatchOptions")
    """The match options that you can use to filter your results. Valid values: EQUALS - Matches the values that you
    specify. ABSENT - Matches costs that have no value for the key. Omit Values. CASE_SENSITIVE - Use only with EQUALS.
    Values are always matched case-sensitively. Default values are EQUALS and CASE_SENSITIVE."""


class ProductAttributeValuesAwsCostExplorerServiceOperationsApiDict(TypedDict):
    key: str
    values: NotRequired[list[str]]
    match_options: NotRequired[list[MatchOptionAbsentOrStr]]
