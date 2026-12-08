from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Overwrite(str, Enum):
    """The rule to follow when generating a version of the data export file. You have the choice to overwrite the
    previous version or to be delivered in addition to the previous versions. Overwriting exports can save on Amazon S3
    storage costs. Creating new export versions allows you to track the changes in cost and usage data over time."""

    CREATE_NEW_REPORT = "CREATE_NEW_REPORT"
    OVERWRITE_REPORT = "OVERWRITE_REPORT"

    __str__ = str.__str__


OverwriteOrStr: TypeAlias = Annotated[Overwrite | str, open_enum_validator(Overwrite)]
