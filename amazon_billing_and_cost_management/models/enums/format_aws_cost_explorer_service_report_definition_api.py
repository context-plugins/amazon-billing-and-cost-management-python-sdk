from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatAwsCostExplorerServiceReportDefinitionApi(str, Enum):
    TEXT_O_RCSV = "textORcsv"
    PARQUET = "Parquet"

    __str__ = str.__str__


FormatAwsCostExplorerServiceReportDefinitionApiOrStr: TypeAlias = Annotated[
    FormatAwsCostExplorerServiceReportDefinitionApi | str,
    open_enum_validator(FormatAwsCostExplorerServiceReportDefinitionApi),
]
