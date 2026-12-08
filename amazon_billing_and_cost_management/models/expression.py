from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_values import CostCategoryValues, CostCategoryValuesDict
from .dimension_values import DimensionValues, DimensionValuesDict
from .product_attribute_values import ProductAttributeValues, ProductAttributeValuesDict
from .tag_values import TagValues, TagValuesDict


class Expression(SdkBaseModel):
    or_: Optional[list[Expression]] = Field(default=UNSET, alias="Or")
    """Return results that match either Dimension object."""

    and_: Optional[list[Expression]] = Field(default=UNSET, alias="And")
    """Return results that match both Dimension objects."""

    not_: Optional[Expression] = Field(default=UNSET, alias="Not")
    dimensions: Optional[DimensionValues] = Field(default=UNSET, alias="Dimensions")
    tags: Optional[TagValues] = Field(default=UNSET, alias="Tags")
    cost_categories: Optional[CostCategoryValues] = Field(default=UNSET, alias="CostCategories")
    product_attributes: Optional[ProductAttributeValues] = Field(default=UNSET, alias="ProductAttributes")


class ExpressionDict(TypedDict):
    or_: NotRequired[list[ExpressionDict]]
    and_: NotRequired[list[ExpressionDict]]
    not_: NotRequired[ExpressionDict]
    dimensions: NotRequired[DimensionValuesDict]
    tags: NotRequired[TagValuesDict]
    cost_categories: NotRequired[CostCategoryValuesDict]
    product_attributes: NotRequired[ProductAttributeValuesDict]
