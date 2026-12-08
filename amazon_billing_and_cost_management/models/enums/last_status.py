from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastStatus(str, Enum):
    """An enum that gives the status of a report delivery."""

    SUCCESS = "SUCCESS"
    ERROR_PERMISSIONS = "ERROR_PERMISSIONS"
    ERROR_NO_BUCKET = "ERROR_NO_BUCKET"

    __str__ = str.__str__


LastStatusOrStr: TypeAlias = Annotated[LastStatus | str, open_enum_validator(LastStatus)]
