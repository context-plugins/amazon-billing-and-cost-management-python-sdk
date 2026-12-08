from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CostOptimizationHubResourceNotFoundException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The identifier of the resource that was not found."""


class CostOptimizationHubResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_id: str
