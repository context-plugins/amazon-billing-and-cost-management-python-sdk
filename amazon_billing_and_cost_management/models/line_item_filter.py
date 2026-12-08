from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_line_item_filter import AttributeLineItemFilterOrStr
from .enums.match_option_line_item_filter import MatchOptionLineItemFilterOrStr
from .enums.value_line_item_filter import ValueLineItemFilterOrStr


class LineItemFilter(SdkBaseModel):
    attribute: AttributeLineItemFilterOrStr = Field(alias="Attribute")
    """The attribute of the line item filter. This specifies what attribute that you can filter on."""

    match_option: MatchOptionLineItemFilterOrStr = Field(alias="MatchOption")
    """The match criteria of the line item filter. This parameter specifies whether not to include the resource value
    from the billing group total cost."""

    values: Optional[list[ValueLineItemFilterOrStr]] = Field(default=UNSET, alias="Values")
    """The values of the line item filter. This specifies the values to filter on. Currently, you can only exclude
    Savings Plans discounts."""

    attribute_values: Optional[list[str]] = Field(default=UNSET, alias="AttributeValues")
    """The values of the line item filter. This specifies the values to filter on."""


class LineItemFilterDict(TypedDict):
    attribute: AttributeLineItemFilterOrStr
    match_option: MatchOptionLineItemFilterOrStr
    values: NotRequired[list[ValueLineItemFilterOrStr]]
    attribute_values: NotRequired[list[str]]
