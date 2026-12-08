from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionAwsCostExplorerServiceReportDefinitionApi(str, Enum):
    ZIP = "ZIP"
    GZIP = "GZIP"
    PARQUET = "Parquet"

    __str__ = str.__str__


CompressionAwsCostExplorerServiceReportDefinitionApiOrStr: TypeAlias = Annotated[
    CompressionAwsCostExplorerServiceReportDefinitionApi | str,
    open_enum_validator(CompressionAwsCostExplorerServiceReportDefinitionApi),
]
