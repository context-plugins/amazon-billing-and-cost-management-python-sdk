from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnvironmentModel(str, Enum):
    """The environment identifier for the supplier in the procurement portal. PROD for production env, or TEST for
    sandbox/test env."""

    PROD = "PROD"
    TEST = "TEST"

    __str__ = str.__str__


EnvironmentModelOrStr: TypeAlias = Annotated[EnvironmentModel | str, open_enum_validator(EnvironmentModel)]
