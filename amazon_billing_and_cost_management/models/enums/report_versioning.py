from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportVersioning(str, Enum):
    """Whether you want Amazon Web Services to overwrite the previous version of each report or to deliver the report in
    addition to the previous versions."""

    CREATE_NEW_REPORT = "CREATE_NEW_REPORT"
    OVERWRITE_REPORT = "OVERWRITE_REPORT"

    __str__ = str.__str__


ReportVersioningOrStr: TypeAlias = Annotated[ReportVersioning | str, open_enum_validator(ReportVersioning)]
