from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_action_definition import IamActionDefinition, IamActionDefinitionDict
from .scp_action_definition import ScpActionDefinition, ScpActionDefinitionDict
from .ssm_action_definition import SsmActionDefinition, SsmActionDefinitionDict


class Definition(SdkBaseModel):
    iam_action_definition: Optional[IamActionDefinition] = Field(default=UNSET, alias="IamActionDefinition")
    scp_action_definition: Optional[ScpActionDefinition] = Field(default=UNSET, alias="ScpActionDefinition")
    ssm_action_definition: Optional[SsmActionDefinition] = Field(default=UNSET, alias="SsmActionDefinition")


class DefinitionDict(TypedDict):
    iam_action_definition: NotRequired[IamActionDefinitionDict]
    scp_action_definition: NotRequired[ScpActionDefinitionDict]
    ssm_action_definition: NotRequired[SsmActionDefinitionDict]
