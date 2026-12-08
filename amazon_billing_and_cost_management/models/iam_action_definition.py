from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamActionDefinition(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the policy to be attached."""

    roles: Optional[list[str]] = Field(default=UNSET, alias="Roles")
    """A list of roles to be attached. There must be at least one role."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """A list of groups to be attached. There must be at least one group."""

    users: Optional[list[str]] = Field(default=UNSET, alias="Users")
    """A list of users to be attached. There must be at least one user."""


class IamActionDefinitionDict(TypedDict):
    policy_arn: str
    roles: NotRequired[list[str]]
    groups: NotRequired[list[str]]
    users: NotRequired[list[str]]
