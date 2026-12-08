from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbInstanceConfiguration(SdkBaseModel):
    db_instance_class: Optional[str] = Field(default=UNSET, alias="dbInstanceClass")
    """The DB instance class of the DB instance."""


class DbInstanceConfigurationDict(TypedDict):
    db_instance_class: NotRequired[str]
