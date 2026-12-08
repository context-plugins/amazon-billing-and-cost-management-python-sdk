from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_resource_association import CostCategoryResourceAssociation, CostCategoryResourceAssociationDict


class ListCostCategoryResourceAssociationsResponse(SdkBaseModel):
    cost_category_resource_associations: Optional[list[CostCategoryResourceAssociation]] = Field(
        default=UNSET, alias="CostCategoryResourceAssociations"
    )
    """A reference to a cost category association that contains information on an associated resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class ListCostCategoryResourceAssociationsResponseDict(TypedDict):
    cost_category_resource_associations: NotRequired[list[CostCategoryResourceAssociationDict]]
    next_token: NotRequired[str]
