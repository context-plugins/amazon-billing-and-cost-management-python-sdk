from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionType(str, Enum):
    """The type of action. This defines the type of tasks that can be carried out by this action. This field also
    determines the format for definition."""

    APPLY_IAM_POLICY = "APPLY_IAM_POLICY"
    APPLY_SCP_POLICY = "APPLY_SCP_POLICY"
    RUN_SSM_DOCUMENTS = "RUN_SSM_DOCUMENTS"

    __str__ = str.__str__


ActionTypeOrStr: TypeAlias = Annotated[ActionType | str, open_enum_validator(ActionType)]
