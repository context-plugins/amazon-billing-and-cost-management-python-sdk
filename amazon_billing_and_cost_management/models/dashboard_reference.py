from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DashboardReference(SdkBaseModel):
    arn: str
    """The ARN of the referenced dashboard."""

    name: str
    """The name of the referenced dashboard."""

    description: Optional[str] = UNSET
    """The description of the referenced dashboard."""

    type_: Literal["CUSTOM"] = Field(default="CUSTOM", alias="type")
    """The dashboard type."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the dashboard was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the dashboard was last modified."""


class DashboardReferenceDict(TypedDict):
    arn: str
    name: str
    description: NotRequired[str]
    type_: Literal["CUSTOM"]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
